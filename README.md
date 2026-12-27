# Computational work on Idaté and Lakalei

Idaté and Lakalei are two closely related Austronesian languages of central Timor-Leste. Scholars disagree about which of their neighbors they belong with. This repository holds a paper that tests the two main proposals by computer, with all of its data, code, rules and results.

**Paper:** *Where do Idaté and Lakalei belong? A pre-registered lexical-phylogenetic test of two classifications of Timor's Austronesian languages.* Dennis Crowley, Phaistos Labs. Working paper, December 2026.

**[Read the paper (PDF)](paper/liabut.pdf)** · [Supplement (PDF)](paper/liabut_supplement.pdf) · [Read it on GitHub](paper/liabut.md) · [How to cite](#how-to-cite)

Many files here call the study by its short name, Liabut.

## The question

| Proposal | Idaté and Lakalei belong with |
|---|---|
| Hull | **Central Timor**: their neighbors Mambae, Kemak and Tokodede |
| Grimes and Edwards (2026) | **Timor-Babar**: a larger group that includes Tetun and the languages further east |

Grimes and Edwards also treat Central Timor as a real group, but leave Idaté and Lakalei out of it and put Welaun in.

![Map of Timor and nearby islands showing the 24 languages in the tree analyses. Idaté and Lakalei lie between the Central Timor languages and the Eastern Timor languages.](paper/figures/map.png)

*Figure 1 of the paper. Idaté and Lakalei (red) lie between Central Timor (blue) and the Eastern Timor languages, which Grimes and Edwards place in Timor-Babar (dark gray).*

## The answer so far

**The question is still open.** The evidence does not establish either placement.

- **Vocabulary does not settle it.** Family trees built from basic words put the two languages beside Central Timor. That result changes with the choice of languages and with how related words are identified, and it did not meet the rules set in advance.
- **Sound changes lean only weakly towards Timor-Babar.** The words that had \*p in the ancestral language mostly side with Timor-Babar. The words that had \*b all side with Central Timor. Once the words are weighed, Lakalei is undecided, and Idaté leans to Timor-Babar only if \*ŋ is counted.
- **\*ŋ is doubtful evidence.** Edwards (2021) no longer accepts it as support for Timor-Babar.

An asterisk marks a sound reconstructed for an ancestral language, not one recorded from speakers.

## The evidence in the paper

"Informative" words are those where the two groups usually have different sounds, so that a word can point one way or the other.

| Evidence | Result | When the rule was set |
|---|---|---|
| Vocabulary, original rule | Unresolved | Before any analysis |
| Vocabulary, second-round rule | Unresolved: one of four conditions met | Before the second round, but after the first results were known |
| Family trees from vocabulary | Beside Central Timor (posterior probability 0.91), but sensitive to the choices made | Exploratory |
| \*p and \*ŋ words | With Timor-Babar in 10 of 11 informative words for Idaté and 9 of 11 for Lakalei | After earlier results were known |
| \*b words | With Central Timor in all 9 informative words for Idaté and all 8 for Lakalei | After earlier results were known |
| The same words, weighed by how regular each sound is in the two groups | Lakalei undecided. Idaté leans to Timor-Babar, but not if \*ŋ is left out | Exploratory |
| Borrowed words | No evidence that loans from Papuan languages create the link to Central Timor, or that loans from Tetun hide it. Hidden Tetun influence cannot be ruled out | Exploratory |

## Later tests, not in the paper

These tests were added from 24 to 27 December 2026 and are exploratory. Their rules were written down first, though earlier results were already known. None of them settles the question.

| Question | Result | Details |
|---|---|---|
| Do Idaté and Lakalei have different outside ties when tested separately? | Not established: a difference appears in one of four runs | [E60](results/LITERATURE.md#thirteenth-round-idaté-and-lakalei-separately-addendum-20) |
| Are they each other's closest relatives? | Not confirmed under the rule. Each is the other's closest match in all four runs, but support reaches the required 95% in only three | [E61](results/LITERATURE.md#thirteenth-round-idaté-and-lakalei-separately-addendum-20) |
| Do more Idaté words from Ferreira's (2005) dictionary help? | No: it gave two new \*p words, and the rule needed three | [E63](results/LITERATURE.md#fourteenth-round-ferreiras-dictionary-and-a-recount-addendum-21) |
| Does any sound change or point of grammar decide the matter? | No: none of 15 candidates passes the rules for either side | [E70](results/LITERATURE.md#seventeenth-round-what-would-settle-it-addendum-26) |
| Are the \*b words loans from a lost Austronesian language? | Not for Idaté. The same holds for Lakalei only once two later sources are added. There are too few \*p words to test | [E71](results/LITERATURE.md#eighteenth-round-are-the-b-words-or-the-p-words-loans-addendum-28) |
| What follows if the published claims are true? | Three positions remain possible: inside Central Timor, a sister of it, or inside Timor-Babar. The \*b words can support only the first | [E72](results/literature/e72_published_claims.md) |
| Did Welaun, a Central Timor language, borrow its \*p words from Tetun? | Cannot tell: 16 of 18 words are unclear. If it did, \*p would count for more | [E73](results/literature/e73_welaun_loans.md) |
| In this region, did \*b become *h* only where \*p had not? | No: Makuva has *h* for both | [E74](results/literature/e74_labial_chain.md) |
| Is Galoli the closest language in its sound changes? | Not shown: it ranks sixth or seventh | [E75](results/literature/e75_neighbours.md) |
| Do Idaté and Lakalei share many words found nowhere else? | No: three were found, and the claim needed five | [E76](results/literature/e76_shared_words.md) |
| Can grammar, number systems, pronoun systems or distance decide the matter? | No: none of the four does | [E78 to E81](results/literature/e78_beyond_vocabulary.md) |
| Are they outside the group formed by Mambae, Kemak and Tokodede? | Weak evidence only: those three have new words for 'he, she' and 'they', and Idaté and Lakalei keep the older ones. But the new words may have spread between the three later | [E82](results/literature/e78_beyond_vocabulary.md#e82-outside-nuclear-central-timor), [E83](results/literature/e83_pronouns_and_placement.md) |
| Does published grammar separate the places still open? | No: none of five candidates does | [E85](results/literature/e83_pronouns_and_placement.md) |
| Does the extra *h* in Lakalei 'tail' link it to Central Timor? | No: Tetun adds the same *h*, and Lakalei adds it by itself in 'rain' | [E86](results/literature/e86_inserted_h.md) |

**A proposal about Galoli.** The search also suggests that Galoli, a neighboring Timor-Babar language, lost \*p completely, and that the *h* in some of its numerals is an old prefix. Eight words support this, but only three of them are new and the rule asked for five, so it remains a proposal. One word, *hihir* 'choose', may count against it. It does not place Idaté and Lakalei. See [E77](results/literature/e77_galoli.md).

## Find the evidence

| To see | Go to |
|---|---|
| Word lists and other data | [`data/`](data), [`derived/`](derived/README.md), [data dictionary](DATA_DICTIONARY.md) |
| The rules, and every dated addition to them | [Protocol](PROTOCOL.md) |
| Main-text estimates, each with its source file | [`results/principal_estimates.csv`](results/principal_estimates.csv) |
| Results under the original rules | [Decision](results/decision.json), [report](results/REPORT.md) |
| All later analyses, round by round | [Record](results/LITERATURE.md), [result files](results/literature) |
| The 47 word comparisons that matter most | [Comparisons](derived/audit/decisive_comparisons.csv), [every exclusion and its reason](derived/audit/exclusions.csv) |
| Sound changes | [Counts by word](results/literature/e58_etymon_counts.csv), [forms behind them](results/literature/e58_etyma_audit.csv), [\*p words](derived/audit/p_reflexes.csv), [sounds by language](derived/reflex_atlas), [changes by language](derived/sound_change_matrix) |
| Weighing the words, and the loan tests | [Weights](results/literature/e67_regularity.json), [Papuan loans](results/literature/e68_direction.json), [Tetun loans](results/literature/e69_tetun.json) |
| Welaun, the paper's second question | [Section in the paper](paper/liabut.md#welaun-c2) |
| Source of the paper and its figures | [`paper/latex/liabut.tex`](paper/latex/liabut.tex), [`paper/make_figures.py`](paper/make_figures.py) |
| Code | [`src/`](src), numbered in the order it was written |
| Working documents the paper does not rely on | [`notes/`](notes) |

## Reproduce the results

```bash
pip install -r requirements.txt
bash reproduce.sh principal   # main-text estimates, figures and PDFs, from stored word codings and trees
bash reproduce.sh full        # everything from the original data (many hours)
bash paper/build.sh           # figures and PDFs only
```

Python packages are not enough on their own: building the PDFs needs pandoc and LaTeX, and the full run needs IQ-TREE and MrBayes. [REPLICATION.md](REPLICATION.md) lists the versions and says what counts as agreement. [FULL_REPRODUCTION.md](FULL_REPRODUCTION.md) gives every command and marks the steps that need files obtained by hand.

## What has been checked, and what has not

- **Automated checks** run on every change. [`qa/`](qa/README.md) describes them and their limits.
- **An [internal check with separate code](qa/independent_check_2026-12-24.md)** rebuilt the word lists and the sets of related words exactly. It also recounted the sound-change words, found some that had been missed, and confirmed the direction of the result.
- **An [internal rerun of the trees](qa/tree_rerun_2026-12-24.md)** with new random seeds matched 31 of the 33 main-text estimates within the set tolerances. The other two did not change any conclusion. Some slower analyses were not rerun.
- **Still needed:** a [review by a specialist in these languages](SPECIALIST_REVIEW.md) and a [replication by someone outside the study](REPLICATION.md). Both files say what to do.

## How to cite

> Crowley, Dennis. 2026. Where do Idaté and Lakalei belong? A pre-registered lexical-phylogenetic test of two classifications of Timor's Austronesian languages. Working paper, Phaistos Labs. https://github.com/Project-Phaistos/idate_lakalei_tracing

[CITATION.cff](CITATION.cff) has the same reference in machine-readable form. If you use the data, please also cite the original sources in [PROVENANCE.md](PROVENANCE.md).

## License

The code is under the [MIT license](LICENSE). The data keep the terms of their original sources, and not all of them are open. Check [PROVENANCE.md](PROVENANCE.md) before reusing any.
