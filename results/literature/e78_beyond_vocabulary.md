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
