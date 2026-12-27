"""Addendum 36, E83: does 'he, she' keep *R where the variety keeps it elsewhere?

Usage: python src/59_addendum36_pronouns.py LEXIRUMAH_CLDF_DIR
The words are those with medial *R in Grimes and Edwards (2026), tables 05-05 and 05-06.
"""
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "results/literature"
GROUP = ("kema1243", "tuku1254", "mamb1306")

# etymon: (concepts, pattern where *R is kept, pattern where it is lost)
WORDS = {
    "*duRi bone": (["bone"], r"^[rl]uri", r"(^|_)rui"),
    "*kaRat bite": (["to_bite"], r"^k?arat", r"^(k?aa?ta?|kaa)$"),
    "*baqəRu new": (["new"], r"^hee?ru", r"^hee?u"),
    "*diRus bathe": (["to_bathe"], r"^[rdl]iri?us", r"^(la)?(riu|rio|diu|duis|ruis)"),
    "*waRi day": (["day_after_tomorrow", "day_before_yesterday"], r"ari_?rua", r"airu"),
    "*ñaRa brother": (["brother", "older_brother"], r"^nara", r"^naar$"),
    "*ma-iRaq red": (["red"], r"^mera", r"^(meak|miak|mea$|meeo)"),
    "*daRaq blood": (["blood"], r"^(lara|laar|lala)", r"^raa"),
    "*laRiw run": (["to_run"], r"^flaer", r"^pə?ɐ?lai"),
}
KEPT_SET = ["*ñaRa brother", "*ma-iRaq red", "*daRaq blood", "*laRiw run"]  # table 05-06


def normalize(form):
    form = re.sub(r"(.)ː", r"\1\1", form)
    form = re.sub(r"[ʔˈˌ+ˑ\u0306]", "", form)
    return form.translate(str.maketrans("ɾɛɔɑ", "reoa"))


def main(cldf):
    forms = defaultdict(lambda: defaultdict(list))
    with open(Path(cldf) / "forms.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["Lect_ID"].startswith(GROUP):
                forms[row["Lect_ID"]][row["Concept_ID"]].append(row["Form"])

    rows, summary = [], []
    for lect in sorted(forms):
        pronouns = [p for p in forms[lect]["3sg"]]
        if not pronouns:
            continue
        outcome = {}
        for word, (concepts, kept, lost) in WORDS.items():
            for form in (f for c in concepts for f in forms[lect][c]):
                plain = normalize(form)
                result = "kept" if re.search(kept, plain) else "lost" if re.search(lost, plain) else ""
                rows.append([lect, word, form, result or "other word"])
                if result:
                    if outcome.setdefault(word, result) != result:
                        raise ValueError(f"{lect}: conflicting outcomes for {word}")
        has_r = any("r" in normalize(p) for p in pronouns)
        kept = [w for w, o in outcome.items() if o == "kept"]
        in_set = [w for w in outcome if w in KEPT_SET]
        kept_set = [w for w in in_set if w in kept]
        summary.append({
            "lect": lect, "pronoun": pronouns, "pronoun_has_r": has_r,
            "words": len(outcome), "kept": len(kept),
            "fits": (has_r == (len(kept) * 2 > len(outcome))) if len(outcome) >= 3 else None,
            "table_05_06_words": len(in_set), "table_05_06_kept": len(kept_set),
            "fits_table_05_06_only": (has_r == (len(kept_set) * 2 > len(in_set))) if in_set else None,
        })

    tested = [s for s in summary if s["fits"] is not None]
    fitting = [s for s in tested if s["fits"]]
    second = [s for s in summary if s["fits_table_05_06_only"] is not None]
    result = {
        "varieties": len(summary), "tested": len(tested), "fit": len(fitting),
        "both_types_among_fits": len({s["pronoun_has_r"] for s in fitting}) == 2,
        "second_reading_tested": len(second),
        "second_reading_fit": sum(s["fits_table_05_06_only"] for s in second),
    }
    result["inherited"] = len(fitting) >= 0.8 * len(tested) and result["both_types_among_fits"]
    with open(OUT / "e83_r_words.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["Lect_ID", "Etymon", "Form", "R"])
        writer.writerows(rows)
    (OUT / "e83_pronouns.json").write_text(
        json.dumps({"result": result, "varieties": summary}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=1))
    for s in summary:
        print(s["lect"], s["pronoun"], f"{s['kept']}/{s['words']}", s["fits"],
              f"{s['table_05_06_kept']}/{s['table_05_06_words']}", s["fits_table_05_06_only"])


main(sys.argv[1])
