# E83 to E85: testing the pronoun result, and the three places left (Addendum 36)

## Rules, written before the tests

Committed on 27 December 2026, after E82 and before the reflexes, pages and tables named below were looked at for this purpose. C1 stays **unresolved** whatever happens here.

### E83: were the new pronouns inherited, or did they spread?

E82 fails as an argument if *ua, ura* 'he, she' and *romo, roʔo, roːm* 'they' passed between Kemak, Tokodede and Mambae after they had split. The two cases differ in what they predict.

- **'He, she'.** Mambae of Ainaro, Letefoho and Hatu-Udo has *ura*; the other Mambae varieties, Kemak and Tokodede have *ua* or *u*. *Known beforehand:* these forms, and that Grimes and Edwards say Mambae often keeps \*R while Kemak and Tokodede lose it. *Not looked at:* how each Mambae variety treats \*R.
  - *Prediction if inherited from a form with \*R:* a variety has *r* in the pronoun if, and only if, it mostly keeps medial \*R elsewhere.
  - *Test.* Every inherited word with medial \*R recorded for the variety in LexiRumah (at least three). A variety fits if the pronoun and the majority of the words agree.
  - **Inherited** if at least 80% of varieties fit and both types occur among those that fit. **Not regular** if fewer do. A regular match dates the pronoun before the loss of \*R, and so before Kemak, Tokodede and Mambae went their ways.
- **'They'.** The middle consonant is *m* in Kemak and south Mambae and *ʔ* in Tokodede. It is regular only if at least two other words show the same correspondence. Otherwise it is called irregular, and says nothing about date.
- **E82 afterwards.** If 'he, she' is inherited, the doubt about late spread is answered for one item. If it is not regular, E82 is lowered from *supported* to *weakened*.

### E84: what is Idaté *he* 'at'?

Alcantara (2015) is searched in full for *he* and its phrases, and Grimes and Edwards (2026) for *her* in Mambae and Tokodede.

- It **counts against E82** if Idaté *he* can be matched with *her* with the lost *r* explained by at least two other Idaté words that lose final *r* where Mambae has it, and no Timor-Babar source is as good.
- It **does not count** if Idaté regularly keeps that final *r*, or if a Timor-Babar form explains it as well.
- Otherwise it stays a loose end.

### E85: grammar that separates the three places

Chapter 15 and the Central Timor and Timor-Babar chapters of Grimes and Edwards (2026), searched in full for Lakalei, Idaté and Welaun together with grammar. Each candidate is judged by Addendum 26, Rule 2 (a) to (d), and listed whether it passes or not. In addition, a form shared by Lakalei or Idaté with *Welaun and all of Kemak, Tokodede and Mambae* would favor a place in or beside Central Timor, and one shared with Welaun *only* would favor a place inside Central Timor beside it.

## Results

| Test | Result | Effect |
|---|---|---|
| E83, 'he, she' | **Not regular** | E82 goes from *supported* to **weakened** |
| E83, 'they' | **Irregular** | Says nothing about date |
| E84, Idaté *he* 'at' | **Does not count** | None on E82 |
| E85, grammar for the three places | **Nothing passes** | All three places stay open |

### E83

Script: `src/59_addendum36_pronouns.py`. Every word used: `e83_r_words.csv`. Counts: `e83_pronouns.json`. The words are the nine with medial \*R in Grimes and Edwards's tables 05-05 and 05-06. *Decided while writing the script, after the forms had been seen:* using those tables to define "inherited", and counting only words that match them.

| Varieties | 'He, she' | \*R kept elsewhere | Fits? |
|---|---|---|---|
| Kemak (6), Tokodede (1) | *ua, uː*; Kutubaba *bua* | 0 of 6 to 9 words | Yes |
| Northwest and central Mambae (7) | *ua* | 2 of 6 or 3 of 7 | Yes |
| Mambae of Betano (1) | *ua* | 2 of 6 | Yes |
| Mambae of Ainaro, Letefoho, Hatu-Udo (3) | *ura* | 1 of 4, 4 of 8, 2 of 6 | **No** |

- 15 of 18 varieties fit, which is over 80%. But all 15 are of the *ua* type, and the rule asked for both types. Not one variety with *ura* fits. So the pronoun is **not regular**.
- **A second reading, not in the rules, gives the same answer.** \*R was lost in some words in all of Central Timor, and kept by Mambae in others (*nara* 'brother', *mera* 'red', *lara* 'blood'). If only the second kind is counted, the *ura* varieties fit, but the eight Mambae varieties with *ua* do not: 10 of 18.
- **What this may mean.** Northwest and central Mambae have *ua* where one might expect *ura*. They may have taken it from Kemak or Tokodede next to them. Or *ura* may be a separate word: in Letefoho *ura* also means 'that', beside *uri* 'this'. Neither idea was tested.
- **'They'.** Tokodede *rɔʔɔ* beside Kemak *romo* is the only word found in LexiRumah where Tokodede has *ʔ* for an *m* in Kemak. Elsewhere it keeps *m*: *liːm* 'five', *kɑmi* 'we', *kimi* 'you'. So it is irregular.

**E82 is weakened.** The new pronouns are still in every recorded variety of Kemak, Tokodede and Mambae, and still missing from Lakalei and Idaté. But nothing shows that they are older than the split of those three languages. They may have spread between neighbors later, and would then say little about where Lakalei and Idaté come from.

**\*b again.** The conclusion that \*b > *h* gives Central Timor no support needed E82, so it is weakened with it. The conditional result of E72 (T3) is untouched: if the published classification is right, \*b counts for Central Timor only if the pair sit inside that group.

### E84

- Alcantara (2015) has *hɛ* in four example sentences (pp. 131–132), always for a place: *hɛ ˈada* 'at home', *hɛ hatuˈilet* 'in the hole'. It never has an *r*.
- Idaté keeps final *r* where Mambae has it: *wɛːr* 'water' (Klamer and Alcantara), *oːr* 'bamboo', *ear* 'kill', *tur* 'knee', *pɑtaːr* 'maize'. Two words seem to lose it. *Weː* 'water' is only in Dawson's list from Cribas, against the two others. *Keʔe* 'dig', beside Mambae *kɛːr*, is the same as Tetun *keʔe* and is probably a loan.
- So *he* is not regularly *her*, and by the rule it **does not count** against E82. Its origin is still unexplained. Tetun *iha* 'at' has the *h* but not the vowel. Short grammatical words often wear down irregularly, so a link with *her* is not ruled out.

### E85

In connection with grammar, the declared chapters give only these candidates. For table 15-09 the authors list Welaun but not Lakalei or Idaté.

| Feature | Where | Verdict under Rule 2 |
|---|---|---|
| Subject prefixes on verbs (Idaté *u-, o-, na-, ta-, ra-*) | Table 13-21 | Fails (a): inherited. Welaun has them too (E70) |
| Possessor before the noun | Table 15-09 | Fails (c): every language of Timor in the table has it |
| Inseparable things (body parts, kin) marked differently | Table 15-09 | Fails (b) and (c): Welaun and Kemak have it, south Mambae does not, Helong and Selaru do |
| Negative at the end of the clause | Table 15-09 | Fails (b): in no Central Timor language listed, and only some of Timor-Babar |
| Numbers built by adding | Table 15-09 | Fails (b): only south Mambae in Central Timor, as in E79 |

- The authors themselves put these features of table 15-09 down to contact.
- What they say about where Lakalei and Idaté belong rests on sounds and words (sections 04-02 to 04-04). They place them in Timor-Babar and say that they "may belong" with Eastern Timor.
- No point of grammar was found that Lakalei or Idaté share with Welaun and all of Kemak, Tokodede and Mambae, or with Welaun only. **Nothing separates the three places.**

### Where this leaves the question

The three places are still open: beside Welaun, a sister of Central Timor, and inside Timor-Babar. The fourth, inside the group of Kemak, Tokodede and Mambae, has only weakened evidence against it, so it cannot be closed either.

### The Kemak grammar, read directly

Mandaru et al. (1998) had been used through automatic summaries. The user supplied the scan on 27 December 2026. The passages below were checked on the page images; the rest was searched in the scan's text, which has recognition errors. Page numbers are the printed ones.

| Point | On the page | Earlier statement |
|---|---|---|
| Pronouns | *au, o, ua; ami, ita, ami, romo* (table, p. 30). 'You' (plural) is *ami* in the table but *emi* in sentences (p. 78) | *ua*, *romo*: right |
| 'Twenty' | *gulurua*, and *gululima* 'fifty' (p. 49) | Right |
| Verbs | No subject prefixes: *ua tai la* 'he doesn't go', *romo tai nio* 'they don't steal' (p. 43). The prefixes listed (p. 46) mark no person | Right |
| 'Not' | *tai* (p. 43), *maki*, *hei tai* 'not yet' (p. 78) | Right |
| 'Cry' | *sio* (pp. 30, 106) | Right |
| *ma-* | On verbs and adjectives, for a state or becoming (p. 46) | Right |
| Plural possessor *-r* | Only in the texts: *romo anar* 'their child', *romo galar* 'their name' (p. 113). The section on suffixes gives *-g, -m, -n* and explains *-r* differently (pp. 50-52) | Right, but the authors do not say so |

**New: the old word for 'they' may survive in Kemak.** 'Their house' is *romo siran uma* (p. 115), and 'their garden' is *romo sian asi* (p. 114). *Siran* looks like the old pronoun \*si ida, the source of Lakalei and Idaté *sira*, kept before a possessed noun after *romo* took over elsewhere. It could also be borrowed: Tetun has *sira* too. There is one example of each form, and *sian* may be a misprint.

- **If it is inherited,** *romo* did not fully replace the old pronoun in Kemak. The common ancestor could then have had both, and a language with *sira* would not be shut out of the group so easily.
- **If it is borrowed,** Kemak took part of Tetun's 'they' while keeping *romo*, as some central Mambae varieties do with *roː sira*. E82 put the Mambae case down to Tetun; an inherited leftover is possible there as well.
- This was noticed while reading, not predicted, and the two cannot be told apart from these examples. **No verdict changes.** E82 stays *weakened*, with one more doubt.

Bovensiepen (2011) has also been read in full, with small corrections to [E78's section on settlement](e78_beyond_vocabulary.md#settlement-politics-and-genetics).
