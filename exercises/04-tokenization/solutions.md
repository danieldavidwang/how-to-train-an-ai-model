# Part 4 · What I found

[Try the experiments first](experiments.md) · [Read my implementation](../../model/tokenizer.py)

## 1. A word we never changed

The first three merges still give us *pl*, *pla* and *play*. We now see *e + d* in 350 copies of *played* and 300 copies of *walked*. That's 650 occurrences. We still see *play + e* 600 times.

| Word | Original | With 300 copies of walked |
| --- | --- | --- |
| playing | `[play][i][n][g]` | `[play][i][n][g]` |
| played | `[playe][d]` | `[play][ed]` |
| player | `[playe][r]` | `[play][e][r]` |

Changing what we collect can change how we represent a word we already had. Merely encoding *walked* keeps the original rules fixed.

## 2. The tie

We need 350 + *k* to exceed 600. At 250 additional copies the counts tie. We reach *play + e* before *e + d* in *played*, so *play + e* keeps its place. **251** additional copies are enough. If we read the *walked* examples first, we encounter *e + d* first and 250 suffices.

## 3. Our two counters

| Merges | New entry | Vocabulary entries | Positions N | Choices V including START | Output scores NV |
| ---: | --- | ---: | ---: | ---: | ---: |
| 0 | — | 256 | 6,400 | 257 | 1,644,800 |
| 1 | 256 · pl | 257 | 5,400 | 258 | 1,393,200 |
| 2 | 257 · pla | 258 | 4,400 | 259 | 1,139,600 |
| 3 | 258 · play | 259 | 3,400 | 260 | 884,000 |
| 4 | 259 · playe | 260 | 2,800 | 261 | 730,800 |

Eventually each of our 1,000 words takes one token. After nine merges we have 265 entries and there are no neighbours left within an example. Asking for twelve gives the same result. The fourth merge removed 153,200 **output scores**. That tells us nothing on its own about elapsed time or the cost of the complete training run.

## 4. Unseen text

*replayed* goes from eight bytes to four IDs, `[114, 101, 259, 100]`. One learned entry, *playe*, accounts for five of those bytes. The sentence about Paris stays at 31 positions. Every merge we learnt traces back to *p* followed by *l*. There isn't a single such pair in that sentence. The multilingual greeting also round-trips even though we never trained on those characters.

## 5. The wrong dictionary

The original IDs for *player* are `[259, 114]`. ID 259 means *playe* in the first vocabulary and *ed* in the second. We get *player* and *edr*. Both strings are valid UTF-8. Python has no reason to complain.

This is why I'd keep the vocabulary and ordered rules with the model weights. Later, a token ID will select an embedding row. If we change what the number means, that row still contains what the model learnt about the old piece.
