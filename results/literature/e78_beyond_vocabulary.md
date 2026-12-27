# E78 to E81: evidence other than vocabulary (Addendum 35)

## Rules, written before the tests

Committed on 27 December 2026, at the request to try means other than vocabulary.

**The question.** Do Lakalei and Idaté belong inside Central Timor, beside it, or inside Timor-Babar? Descent and contact are kept apart. Grammar and number systems can bear on descent, but they also spread by contact. Genes, settlement history and distance bear on who met whom, and never count as evidence of descent here.

**Known beforehand.** Everything in E1 to E77. In particular, E70 found that none of 15 sound changes and points of grammar passes Addendum 26, Rule 2; E53 found that a fuller phonology does not choose; and E5 found that lexical distance follows geographic distance. The Mambae way of counting from six to nine as "five and one" was known in outline. No number system, pronoun set or grammar database had been compared for this addendum. Grambank's language list had been opened (which languages it has and how many features each has), but no feature value.

**Nothing here changes the C1 decision**, which stays unresolved. The four tests are exploratory.

### E78: can the design of a language's grammar place it at all?

Grambank (release on GitHub, `cldf/`) codes up to 195 yes/no points of grammar, by linguists not involved in this study. It has neither Idaté nor Lakalei, and only one Central Timor language, Mambae. Coding Idaté by hand is worth doing only if grammar recovers what is already known. That is tested first.

- **Languages.** Austronesian, between 11.5° and 7° south and 119° and 131° east, at least 100 features answered yes or no. Malay varieties are left out.
- **Distance.** The share of features answered for both languages on which they differ, over features that vary in the sample. At least 60 shared features.
- **Geography.** The distances are regressed on the logarithm of kilometers, and the residuals are used.
- **Condition 1, close relatives.** For languages that have an undisputed close relative in the sample (Baikeno and Termanu; Waimaʔa and Naueti; Iliʔuun and Tugun; Leti and Luang; Hawu and Dhao; Kambera and Lamboya; Manggarai and Rembong; the Lamaholot varieties with Alorese), the closest language by residual is a relative in at least 75%.
- **Condition 2, the large group.** Timor-Babar pairs (Grimes and Edwards 2026) have a lower mean residual than pairs of one Timor-Babar and one outside language, at p < 0.05 when group labels are shuffled 10,000 times (seed 20261227).
- **Condition 3, the contrast that matters.** Mambae's mean residual to Timor-Babar is higher than that of every Timor-Babar language to the rest of Timor-Babar, or of all but one.
- **Reading.** If all three hold, Idaté is coded from Purwa et al. (1994) and placed. If any fails, grammar of this kind can't decide the question, Idaté is not coded, and the test ends there.

### E79: number systems

From LexiRumah and Grimes and Edwards (2026): how 6 to 9, 10, 20 and 100 are built, not which words are used. A shared way of building numbers counts as a grammatical form under Addendum 26, Rule 2, with its conditions (a) to (d) unchanged. The verdict follows Rule 3. A structure that all or most of Central Timor has and Lakalei and Idaté lack is reported as evidence against a place *inside* Central Timor only if it is found in Welaun too; otherwise it can only speak against a place inside the part of Central Timor that has it.

### E80: pronouns as a system

The same rule, for the free pronouns: which persons are kept apart, which are built from another (for example 'they' from 'he' plus a plural word), and any irregular shape. Separate words are listed but do not count.

### E81: are the sound changes what distance predicts?

E5's model with sound changes in place of words. Distance between two varieties is the share of characters on which they differ in `derived/sound_change_matrix/matrix_by_target_position.csv`, with at least 8 shared characters. It is regressed on the logarithm of kilometers over all Austronesian pairs of Timor and nearby islands in that table.

- **Reported:** the mean residual of Lakalei and Idaté to Central Timor and to Eastern Timor (Tetun, Habun, Kawaimina).
- **Reading.** The pair is *closer than distance predicts* to a group if the mean residual is below that of 95% of 10,000 shuffles of the residuals among all pairs that involve no two varieties of one language. If it is so for neither or for both, distance does not separate the two sides, and contact between neighbors explains the mixture as well as descent does.
- The shuffle ignores that pairs sharing a language are not independent, so a result near 5% is not to be trusted.

## E82: are Lakalei and Idaté outside Nuclear Central Timor? Rules, written after E78 to E81 were run

Committed on 27 December 2026, before the check sources named below were opened for this purpose. **Not blind.** While the pronouns and numbers were being compared for E79 and E80, three differences stood out in LexiRumah: Kemak, Tokodede and Mambae have a new word for 'he, she' (*ua*, *u*, *ura*) and for 'they' (*romo*, *roʔo*, *rom*), and say 'twenty' as "ten two" where most neighbors say "two ten". Lakalei, Idaté and Welaun have none of the three. Under E80's own rule new pronoun stems do not count for the larger question, and they are not counted there. This test asks a narrower one.

**Why it matters.** E72 (T3) showed that, if Grimes and Edwards are right about Welaun and Maubara, \*b > *h* can be inherited together with Mambae and Kemak only if Lakalei and Idaté sit *inside* Nuclear Central Timor. \*b is the strongest sound evidence for a link with Central Timor.

**The claim (H).** Lakalei and Idaté do not descend from the ancestor of Kemak, Tokodede and Mambae.

**An item counts** if:

1. the Nuclear Central Timor form is new, and the older one is reconstructed for Proto-Malayo-Polynesian;
2. it is in Kemak, Tokodede and Mambae, in at least 90% of the varieties recorded;
3. Lakalei and Idaté both have a continuation of the older form, each in at least two collections made by different people, or in one if no second collection has the item, which is then said;
4. **the loan check.** Lakalei and Idaté could once have had the new form and replaced it with Tetun's. The Mambae and Kemak varieties show how often that happens: the item counts only if at most one in ten of them has replaced it with the Tetun form. An item that fails this alone is *supporting*.

**Verdict.** H is *supported* with two items that count and none pointing the other way (a new grammatical form shared by Nuclear Central Timor with Lakalei or Idaté and with no Timor-Babar language). It is *weakened* with one. Otherwise it is not shown. "Supported" is the strongest word used: the two pronouns belong to one small system and may not be independent.

**Check sources.** Idaté: Ferreira (2005), Alcantara (2015). Lakalei: ALK1-026 (Kline and do Rego Fernandes 2026). Kemak: Mandaru et al. (1998), already seen for this item (*ua*, *romo*, *gulurua*).

**What this cannot show.** It does not separate the three places that remain: inside Central Timor beside Welaun, a sister of Central Timor, or inside Timor-Babar. C1 stays **unresolved**.

## Results, after the rules (27 December 2026)

| Test | Question | Result |
|---|---|---|
| E78 | Can the general design of the grammar place a language here? | **No.** All three conditions fail, so Idaté was not coded |
| E79 | Do number systems decide between Central Timor and Timor-Babar? | **No.** Nothing passes Rule 2 for either side |
| E80 | Do the pronoun systems decide between them? | **No.** Nothing passes Rule 2 for either side |
| E81 | Are the shared sound changes more than distance predicts? | **No**, to either side |
| E82 | Are Lakalei and Idaté outside the group of Kemak, Tokodede and Mambae? | **Supported**, with two items and one loose end |

C1 stays **unresolved**. What is new is E82: one of the places still open can probably be closed.

### E78

25 languages, 136 features that vary (`e78_grammar.json`, `e78_pairs.csv`).

- **Condition 1 fails.** The closest language is a known relative in 4 of 19 cases (21%); 75% was needed. Waimaʔa comes out closest to Tetun Dili and Leti to Adonara.
- **Condition 2 fails.** Timor-Babar languages are not more alike than other pairs (p = 0.29).
- **Condition 3 fails.** Baikeno, Leti and Luang are as far from the rest of Timor-Babar as Mambae is.

Without the correction for distance, which was not part of the rules, 9 of 19 cases are right, still below 75%.

Grammar of this kind does not find even the close relatives here, so it can't be asked about Idaté. This is a limit of the method in this region, not a finding about Idaté.

### E79: number systems

| | 6 to 9 | 'Twenty' |
|---|---|---|
| Kemak | simple words | ten two (*gulu rua*) |
| Tokodede | five and one, etc. | ten two (*saku ruː*) |
| Mambae, south and northwest | five and one, etc. | ten two (*guːl ruː, haet ruː*) |
| Mambae, central | simple words | two ten (*rua nuːl*) |
| Welaun | simple words | two ten (*rua kulu*) |
| **Lakalei, Idaté** | simple words | two ten (*rua nulu*) |
| Tetun, Habun, Galoli, Daduʔa | simple words | two ten (*rua nulu*) |
| Waimaʔa, Wetar, Amarasi, Helong | simple words | ten two |

- "Two ten" is the older order (\*duha ŋa puluq). Lakalei and Idaté keep it, as does Welaun. "Ten two" is on both sides, so it fails condition (c).
- Counting from five is in neither Kemak nor Welaun, and Naueti has it too.
- **Lakalei mixes two outcomes in its own numbers:** *sakulu* 'ten' with *k* for \*ŋ, but *rua nulu* 'twenty' with *n*. The two contain the same old linker, so they can hardly both be inherited unchanged. This was already noted under E65. The mirror image was not: central Mambae has *sakuːl* 'ten' beside *rua nuːl* 'twenty', where *n* is the foreign sound. Numbers for tens have moved between these languages, and one of Lakalei's two is probably borrowed. Since *n* is the usual outcome in Lakalei, the more likely one is *sakulu*, from a Central Timor language.

### E80: pronouns

- Lakalei and Idaté keep apart the same persons as nearly all their neighbors. No pronoun is built in an unusual way that they share with one side.
- Their set (*au, oː, ni, ita, ami, imi, sira*) is close to Welaun's and Tetun's. The persons and most stems are inherited.
- *N-* in 'he, she' (Lakalei, Idaté *ni*, Habun *niː*, Galoli *ni*, Tetun *nia*) is also in Welaun *nia*. It has the same spread as the loss of \*p: Timor-Babar plus Welaun. It fails condition (c) for the same reason.

### E81

22 varieties, 94 pairs (`e81_distance.json`); sound distance rises with distance on the map (r = 0.42).

- Lakalei and Idaté are not closer than distance predicts to Central Timor (mean residual +0.14) or to Eastern Timor (-0.02; p = 0.35).
- By the declared reading, contact between neighbors explains the mixture of features as well as descent does.
- The residual to Central Timor is on the *far* side. The rule tested only for closeness, so this counts for nothing by itself. The groups are small (8 and 10 pairs) and the pairs overlap.

### E82: outside Nuclear Central Timor

Forms: `e82_forms.csv`. Counts: `e82_grammar_words.json`.

| Item | Proto-Malayo-Polynesian | Kemak, Tokodede, Mambae | Lakalei and Idaté | Varieties with Tetun's form instead | Counts? |
|---|---|---|---|---|---|
| 'he, she' | \*si ia | *ua, uː, ura, ua* (18 of 18 varieties) | *ni*; Idaté of Cribas *ian* | 0 of 18 | **Yes** |
| 'they' | \*si ida | *romo, roʔo, roːm, roː* (20 of 20) | *sira* | 0 of 20 | **Yes** |
| 'twenty' | \*duha ŋa puluq, "two ten" | "ten two" (16 of 20) | "two ten" | 4 of 20 | Supporting only |

- **Second collections.** Idaté *ni* and *siɾa* are in Alcantara (2015: 128–129), beside Klamer's and Dawson's lists. Lakalei *ni* and *sira* are in ALK1-026, beside Klamer's. Ferreira (2005) could not be opened from here, so it was not used. Mandaru et al. (1998) confirm Kemak *ua* and *romo* (p. 30) and *gulurua* (pp. 18, 49), checked on the pages themselves. They also record an older 'they' beside *romo*, in possession: see [the Kemak grammar, read directly](e83_pronouns_and_placement.md#the-kemak-grammar-read-directly).
- **The loan check is the strength of the result.** Central Mambae has taken over Tetun's way of saying the tens, and some of its varieties even add *sira* after their own word (*roː sira* 'they'). Yet all of them kept *ua* and *roː*. So a language here can take a good deal from Tetun without losing these two pronouns. Nor is *ni* simply Tetun *nia*.
- **Welaun** has neither pronoun (*nia, sila*), so they mark Kemak, Tokodede and Mambae, not all of Central Timor. This agrees with Grimes and Edwards's Nuclear Central Timor.

> **Lowered on 27 December 2026: E82 is now *weakened*.** The new pronouns could not be shown to be older than the split of Kemak, Tokodede and Mambae. See [E83](e83_pronouns_and_placement.md). The verdict below is the one first reached.

**Verdict: H is supported.** Lakalei and Idaté probably do not come from the ancestor of Kemak, Tokodede and Mambae.

**What follows for \*b.** If Grimes and Edwards are right about Welaun and Maubara, \*b > *h* could be an inherited link only for a language inside that group (E72, T3). E82 speaks against such a place on separate evidence. \*b > *h* in Lakalei and Idaté then arose on its own or spread by contact, and the strongest sound evidence for placing them with Central Timor loses its force. This rests on both E82 and the published classification.

**What it does not do.** Three places remain: inside Central Timor beside Welaun, a sister of Central Timor, or inside Timor-Babar. Losing evidence for Central Timor is not evidence for Timor-Babar.

**Doubts.**

- The test was thought of after the forms had been seen.
- The two pronouns may have changed together, and so be one piece of evidence rather than two.
- The new pronouns could have spread between Kemak, Tokodede and Mambae after they had split. Lakalei and Idaté would then lack them only because the change did not reach them.
- *Ua, ura* may come from a word for 'that' (Mambae of Letefoho *ura* 'that'). Helong, in Timor-Babar, has *una* 'he, she' and *ua* 'that', so such a change can happen more than once.
- **Loose end.** Idaté *he* 'at' (*he nia* 'here') resembles Mambae and Tokodede *her*. No Timor-Babar language of Timor in LexiRumah has it. It was not counted, because Kemak and Lakalei lack it and the missing *r* is unexplained. That call was made after seeing it. If it did count, H would not be supported.

### Settlement, politics and genetics

These bear on contact only. Nothing found here dates or traces the arrival of Idaté or Lakalei speakers.

- **Samoro.** Stories told in Laclubar, the center of Idaté, say it once had to "listen to orders from the reino of Samoro" (Bovensiepen 2011: 52). Some narrators, all from one origin house, add that it paid Samoro tribute, and that Samoro called on Same, Alas and Barique against it (p. 56). Portuguese records recognize Laclubar as a separate domain only in 1868 (p. 55). Most people in Samoro speak Tetun (census figures as given by German Wikipedia). In Laclubar people often mix Idaté and Tetun today (p. 48). This gives a known setting for Tetun influence on Idaté. The chapter gives no such account for Mambae.
- **Origin stories** say that the first people came out of the land at Laclubar itself (p. 50). They also tell of the first ancestors traveling through the land to find a place to settle, but this summary of them names no homeland elsewhere.
- **Lakalei.** No study of its settlement history was found.
- **Genetics.** No study was found that names Idaté or Lakalei speakers among its samples. Gomes et al. (2017) sampled people in Manatuto and Manufahi, the districts where the two languages are spoken, but pooled them by district; the supplement that may give each person's language could not be opened. They too found that genes and languages do not match. Tumonggor et al. (2014) found no link between genes and language in Belu, West Timor, so genes might not answer the question even if they were sampled.

The chapter was first read through an automatic summary. It has since been read in full in the publisher's web edition, and the points above corrected. That edition has no page numbers, so the page numbers still come from the summary.

### Sources used here

- Bovensiepen, Judith. 2011. Opening and closing the land: land and power in the Idaté highlands. In Andrew McWilliam and Elizabeth G. Traube (eds.), *Land and life in Timor-Leste*, 47–60. Canberra: ANU E Press.
- Gomes, Sibylle M. et al. 2017. Lack of gene–language correlation due to reciprocal female but directional male admixture in Austronesians and non-Austronesians of East Timor. *European Journal of Human Genetics* 25(2): 246–252. doi:10.1038/ejhg.2016.101.
- Skirgård, Hedvig et al. 2023. Grambank reveals the importance of genealogical constraints on linguistic diversity and highlights the impact of language loss. *Science Advances* 9(16). Data: Grambank v1.0 (github.com/grambank/grambank), CC BY 4.0.
- LexiRumah at the commit pinned in `src/01_fetch.sh`; Alcantara (2015), Mandaru et al. (1998), Kline and do Rego Fernandes (2026) and Tumonggor et al. (2014) as in `results/LITERATURE.md`.
