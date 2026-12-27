"""E78, E81 and E82: grammar and distance as evidence other than vocabulary (Addendum 35)

    python3 src/58_addendum35_beyond_vocabulary.py GRAMBANK_CLDF_DIR LEXIRUMAH_CLDF_DIR
        -> results/literature/e78_grammar.json, e78_pairs.csv, e81_distance.json, e82_grammar_words.json, e82_forms.csv
"""
import csv
import hashlib
import json
import math
import os
import re
import sys
from collections import defaultdict
from itertools import combinations

import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "results", "literature")
N, SEED = 10000, 20261227

# Low-level relatives nobody disputes, and Timor-Babar membership from Grimes and Edwards (2026).
RELATIVES = [("baik1238", "term1237"), ("waim1252", "naue1237"), ("iliu1237", "tugu1245"), ("leti1246", "luan1263"),
             ("sabu1255", "dhao1237"), ("kamb1299", "lamb1273"), ("mang1405", "remb1250"),
             ("adon1237", "lama1277", "lewo1244", "alor1247", "sout2896")]
TIMOR_BABAR = {"baik1238", "term1237", "waim1252", "naue1237", "tetu1246", "iliu1237", "tugu1245", "leti1246", "luan1263"}
MALAY = {"kupa1239", "lara1260"}
UNPLACED = {"west2548"}   # West Damar: not in the book's Timor-Babar lists used here, so in neither class

CENTRAL = {"mamb1306-Slete", "kema1243-kaila", "tuku1254", "west2547-welaun"}
EASTERN = {"tetu1245-suai", "habu1241", "waim1252", "midi1237", "naue1237"}
FOCAL = {"laka1255": "Lakalei", "idat1237-cribas": "Idaté"}
OUTSIDE_TIMOR = {"lama1277-lewoi", "sika1262-hewa"}


def rows(path):
    with open(path, encoding="utf-8") as f:
        yield from csv.DictReader(f)


def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (*a, *b))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


def residuals(taxa, features, place, minimum):
    """Differing share for each pair, less what the logarithm of distance predicts."""
    pairs, y, x = [], [], []
    for a, b in combinations(sorted(taxa), 2):
        shared = features[a].keys() & features[b].keys()
        if len(shared) < minimum:
            continue
        pairs.append((a, b))
        y.append(sum(features[a][k] != features[b][k] for k in shared) / len(shared))
        x.append(math.log(max(km(place[a], place[b]), 1)))
    y, x = np.array(y), np.array(x)
    slope, base = np.polyfit(x, y, 1)
    return pairs, y, y - (base + slope * x), float(np.corrcoef(x, y)[0, 1])


def grammar(folder):
    place, name = {}, {}
    for r in rows(os.path.join(folder, "languages.csv")):
        if r["Family_name"] == "Austronesian" and r["Latitude"] and r["ID"] not in MALAY:
            p = float(r["Latitude"]), float(r["Longitude"])
            if -11.5 <= p[0] <= -7 and 119 <= p[1] <= 131:
                place[r["ID"]], name[r["ID"]] = p, r["Name"]
    feats = defaultdict(dict)
    for r in rows(os.path.join(folder, "values.csv")):
        if r["Language_ID"] in place and r["Value"] != "?":
            feats[r["Language_ID"]][r["Parameter_ID"]] = r["Value"]
    feats = {k: v for k, v in feats.items() if len(v) >= 100}
    varies = {p for p in {p for v in feats.values() for p in v} if len({v[p] for v in feats.values() if p in v}) > 1}
    feats = {k: {p: s for p, s in v.items() if p in varies} for k, v in feats.items()}
    pairs, raw, res, r = residuals(feats, feats, place, 60)
    R = {frozenset(p): v for p, v in zip(pairs, res)}

    near = {}
    for group in RELATIVES:
        for a in group:
            if a in feats:
                best = min((o for o in feats if frozenset((a, o)) in R), key=lambda o: R[frozenset((a, o))])
                near[a] = dict(name=name[a], closest=name[best], relative=best in group)
    hit = sum(v["relative"] for v in near.values()) / len(near)

    placed = [t for t in sorted(feats) if t not in UNPLACED]

    def gap(inside):
        within = [R[frozenset(p)] for p in combinations(sorted(inside), 2) if frozenset(p) in R]
        across = [R[frozenset((a, b))] for a in inside for b in placed if b not in inside and frozenset((a, b)) in R]
        return np.mean(within) - np.mean(across)

    tb = TIMOR_BABAR & set(feats)
    observed, rng = gap(tb), np.random.default_rng(SEED)
    null = [gap(set(rng.choice(placed, len(tb), replace=False))) for _ in range(N)]
    p2 = (1 + sum(v <= observed for v in null)) / (N + 1)

    to_tb = {t: float(np.mean([R[frozenset((t, o))] for o in tb if o != t and frozenset((t, o)) in R])) for t in placed}
    above = [name[t] for t in sorted(tb) if to_tb[t] >= to_tb["mamb1306"]]
    with open(os.path.join(OUT, "e78_pairs.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Language_A", "Language_B", "Km", "Difference", "Residual"])
        for (a, b), d, e in zip(pairs, raw, res):
            w.writerow([name[a], name[b], round(km(place[a], place[b])), round(d, 3), round(e, 3)])
    with open(os.path.join(folder, "values.csv"), "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    return dict(values_sha256=digest, languages=len(feats), features=len(varies), r_log_km=round(r, 3),
                condition_1=dict(share=round(hit, 3), holds=hit >= .75, nearest=near),
                condition_2=dict(difference=round(float(observed), 4), p=round(p2, 4), holds=p2 < .05),
                condition_3=dict(mean_residual_to_timor_babar={name[k]: round(v, 3) for k, v in
                                                             sorted(to_tb.items(), key=lambda i: i[1])},
                                 timor_babar_languages_as_far_as_mambae=above, holds=len(above) <= 1))


def distance():
    place = {r["ID"]: (float(r["Latitude"]), float(r["Longitude"])) for r in rows(os.path.join(REPO, "data", "d1", "lects.csv"))}
    feats = {}
    for r in rows(os.path.join(REPO, "derived", "sound_change_matrix", "matrix_by_target_position.csv")):
        t = r.pop("Taxon")
        if t not in OUTSIDE_TIMOR:
            feats[t] = {k: v for k, v in r.items() if v != "?"}
    pairs, _, res, r = residuals(feats, feats, place, 8)
    free = [i for i, (a, b) in enumerate(pairs) if a.split("-")[0] != b.split("-")[0]]
    rng, out = np.random.default_rng(SEED), {}
    for label, focal in (("Lakalei and Idaté", set(FOCAL)), *((v, {k}) for k, v in FOCAL.items())):
        for side, group in (("Central Timor", CENTRAL), ("Eastern Timor", EASTERN)):
            idx = [i for i in free if (pairs[i][0] in focal and pairs[i][1] in group)
                   or (pairs[i][1] in focal and pairs[i][0] in group)]
            null = [res[rng.choice(free, len(idx), replace=False)].mean() for _ in range(N)]
            below = (1 + sum(v <= res[idx].mean() for v in null)) / (N + 1)
            out[f"{label} to {side}"] = dict(pairs=len(idx), mean_residual=round(float(res[idx].mean()), 3),
                                             p=round(below, 4), closer_than_distance_predicts=below < .05)
    return dict(varieties=len(feats), pairs=len(pairs), r_log_km=round(r, 3), results=out)


# Nuclear Central Timor and Tetun outcomes, on forms stripped of length, stress and glottal stops.
ITEMS = {"3sg": (r"b?ur?a?$", r"nia$"), "3pl": (r"ro(m[oa]?|o)?($|_|isi)", r"si(r|l)?a$"),
         "twenty": (r"(sa)?(gu|ku)(lu?)?_|(sagul_)?haet_|sagul_hat_", r"rua_?nulo?u?$")}
NUCLEAR = ("kema1243", "tuku1254", "mamb1306")
SHOWN = NUCLEAR + ("west2547", "laka1255", "idat1237", "tetu124", "habu1241", "galo1243", "dadu1237", "midi1237",
                   "waim1252", "naue1237", "eray1237")


def plain(form):
    for a, b in (("ɔ", "o"), ("ɑ", "a"), ("ɛ", "e"), ("ɾ", "r")):
        form = form.replace(a, b)
    return re.sub(r"[ːˑˈˌʔ.]", "", form)


def replaced(folder):
    """How often each Nuclear Central Timor variety has the group's own form, and how often Tetun's."""
    table, out = [], {}
    for r in rows(os.path.join(folder, "forms.csv")):
        if r["Concept_ID"] in ITEMS and r["Lect_ID"].startswith(SHOWN):
            own, tetun = (bool(re.match(p, plain(r["Form"]))) for p in ITEMS[r["Concept_ID"]])
            table.append([r["Concept_ID"], r["Lect_ID"], r["Form"], r["Source"], "own" if own else "Tetun-like" if tetun else "other"])
    table.sort()
    for item in ITEMS:
        kinds = defaultdict(set)
        for concept, lect, _, _, kind in table:
            if concept == item and lect.startswith(NUCLEAR):
                kinds[lect].add(kind)
        out[item] = dict(varieties=len(kinds), own_form=sum("own" in k for k in kinds.values()),
                         tetun_form_instead=sorted(t for t, k in kinds.items() if k == {"Tetun-like"}),
                         other=sorted(t for t, k in kinds.items() if k == {"other"}))
    with open(os.path.join(OUT, "e82_forms.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Item", "Lect_ID", "Form", "Source", "Kind"])
        w.writerows(table)
    return out


def save(name, obj):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1, default=bool)
        f.write("\n")
    print(json.dumps(obj, ensure_ascii=False, indent=1, default=bool))


if __name__ == "__main__":
    save("e78_grammar.json", grammar(sys.argv[1]))
    save("e81_distance.json", distance())
    save("e82_grammar_words.json", replaced(sys.argv[2]))
