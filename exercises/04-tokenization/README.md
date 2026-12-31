# Part 4 · Build your own tokenizer

Can you write a program that takes a word it has never seen, turns it into a list of integers and recovers every letter? What if I send you a wave instead? 👋🏼

We'll build a byte-level byte pair encoding (BPE) tokenizer using four functions. By the end, you'll have two things you can save, a **vocabulary** mapping IDs to bytes and a list of **rules** in the order we learnt them. We'll use those IDs to look up embeddings in a later chapter.

**Allow 45–90 minutes.** You'll need Python 3.9 or later and some familiarity with functions, loops, lists, tuples and dictionaries. [Set up a working copy](../../README.md#set-up-your-copy) and open [model/tokenizer.py](../../model/tokenizer.py). Run the repository commands below from the repository root.

If you're using [the single file](part4_starter.py), edit it in the folder where you saved it. Use `python3 part4_starter.py` for every stage in place of the repository commands. In the examples and experiments, replace `from model.tokenizer import` with `from part4_starter import`.

Try each example on paper, replace the relevant `raise` line with your own code and run its check. The [hints](hints.md) open one at a time. Keep the [tests](../../tests/test_tokenizer.py) as they are.

## 1. Decode an ID sequence

`decode(ids, vocab) -> str`

Let's start at the finish line. Our model will eventually give us IDs. I'd quite like to read its answer.

- **Input.** A list of valid integer IDs and a vocabulary where `vocab[i]` is a Python `bytes` object. The combined bytes form valid UTF-8.
- **Output.** The original string, including every space and line break.
- **Try it.** With `vocab = [b"play", b" ", b"time"]`, `decode([0, 1, 2], vocab)` should give you `"play time"`. A single ID can stand for several bytes.
- **Watch for.** An empty list should give you `""`. The bytes of 你 can also be split across IDs. Would each piece make sense on its own?

```sh
python3 -m tests decode
```

[Get a hint for decoding](hints.md#decode)

## 2. Replace one pair

`merge(ids, pair, new_id) -> list[int]`

Suppose we've given *pl* a place in our dictionary. How do we change a list that still has a separate entry for *p* and *l*?

- **Input.** A list of IDs, an ordered pair of IDs and the integer that will replace a match.
- **Output.** A fresh list with non-overlapping matches replaced from left to right. Keep the original list intact.
- **Try it.** `merge([1, 2, 3, 2, 3], (2, 3), 260)` should give you `[1, 260, 260]`.
- **Watch for.** Empty lists, single IDs, a match in the final two positions and the two possible matches in `[97, 97, 97]`. Can you use the middle ID twice?

```sh
python3 -m tests merge
```

[Get a hint for merging](hints.md#merge)

## 3. Encode unfamiliar text

`encode(text, rules) -> list[int]`

A reader types a word our tokenizer has never encountered. We need to use the dictionary our model already understands.

- **Input.** A Unicode string and a list of rules of the form `((left_id, right_id), new_id)`. IDs 0 through 255 are the original byte values.
- **Output.** A fresh list of IDs. Apply the fixed rules in the order given, without adding to or modifying them.
- **Try it.** With `rules = [((112, 108), 256), ((256, 97), 257)]`, `encode("replay", rules)` gives `[114, 101, 257, 121]`. Those four pieces are `[r][e][pla][y]`.
- **Watch for.** A rule might use the result of an earlier rule. An earlier rule might apply farther to the right. Keep tabs, leading spaces and characters that need several bytes. With no rules, return the UTF-8 byte values.

```sh
python3 -m tests encode
```

[Get a hint for encoding](hints.md#encode)

## 4. Train a tokenizer

`train(examples, num_merges) -> (vocab, rules)`

So far I've been handing you the rules. How would you decide which pairs deserve a place in the dictionary?

- **Input.** A list of independent strings, including repeated examples, and a non-negative limit on new entries.
- **Output.** A list of byte strings beginning with the 256 individual bytes and an ordered list of the rules your encoder expects. The first new ID is 256.
- **Try it.** For `train(["ab", "ac", "ab"], 1)`, the new entry is `b"ab"` and the rule list is `[((97, 98), 256)]`.
- **Decisions.** Count each neighbouring pair within each example, including overlaps. Pick the most frequent pair. In a tie, keep the first one you encountered reading the rows in order from left to right. Apply your non-overlapping replacement, then count again.
- **Watch for.** Never form a pair across examples. Stop early if no pair remains. Zero merges still gives us our byte vocabulary.

```sh
python3 -m tests train
python3 -m tests
```

[Get a hint for training](hints.md#train)

## Put the four pieces together

Try to predict how many IDs it will take to write *replayed* before running this in a Python session from the repository root.

```python
from model.tokenizer import decode, encode, train

examples = ["playing"] * 400 + ["played"] * 350 + ["player"] * 250
vocab, rules = train(examples, 4)
for text in ["replayed", "The capital of France is Paris.", "你好 👋🏼"]:
    ids = encode(text, rules)
    print(text, ids)
    assert decode(ids, vocab) == text
```

You just built the first component of your language model. Before we do anything with the numbers it gives us, [try changing the data it learnt from](experiments.md). When you're ready, [compare your implementation with mine](https://github.com/danieldavidwang/how-to-train-an-ai-model/blob/part-04-solution/model/tokenizer.py).
