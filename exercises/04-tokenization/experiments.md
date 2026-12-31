# Part 4 · Experiments

Keep your implementation open. For each experiment, write down what you expect to happen **before** you run the code. I find a wrong prediction considerably more interesting than a program that just prints what I expected.

Use one Python session from the repository root. Run this setup first.

```python
from model.tokenizer import decode, encode, train

examples = ["playing"] * 400 + ["played"] * 350 + ["player"] * 250
vocab, rules = train(examples, 4)

def pieces(word, vocabulary, merges):
    return [vocabulary[i] for i in encode(word, merges)]
```

## 1. Can a new word change how we write an old one?

Suppose I add 300 copies of *walked*. I haven't changed a single occurrence of *player*. Will our tokenizer still write it the same way? Which pair do you expect to win the fourth merge?

```python
more = examples + ["walked"] * 300
other_vocab, other_rules = train(more, 4)
for word in ["playing", "played", "player"]:
    print(word, pieces(word, vocab, rules), pieces(word, other_vocab, other_rules))
```

Would calling `encode("walked", rules)` on its own have had the same effect? Think back to [the choices we made in Part 3](https://danieldwang.me/blog/how-to-train-an-ai-model-part-3/).

## 2. Where does the choice change?

What's the **smallest** number of copies of *walked* that would change the fourth merge? Append the copies after the original three groups. Work out which two counts need to meet and what happens at a tie.

```python
for copies in range(301):
    trial, _ = train(examples + ["walked"] * copies, 4)
    if trial[259] != vocab[259]:
        print(copies, trial[259])
        break
```

What happens if you put the new examples first?

## 3. How much does one more entry buy us?

Predict the vocabulary size and the number of token positions after each of the first four merges. What happens if you ask for twelve merges? Could the program run out of pairs?

Suppose we want a prediction for every ordinary token, including the first one in each example. Give the model one extra start marker in its shared vocabulary. With *N* prediction positions and *V* output choices, how many scores will it produce?

```python
for budget in range(13):
    dictionary, learned = train(examples, budget)
    N = sum(len(encode(word, learned)) for word in examples)
    V = len(dictionary) + 1
    print(budget, len(dictionary), N, V, N * V)
```

The product *NV* counts output scores in this example. The rest of the model, the backward pass and the hardware all matter for total training cost.

## 4. Does it work on unfamiliar text?

Our collection contained no copies of *replayed*. How many of our new entries do you expect it to use? How many will help with Paris?

```python
for text in ["replayed", "The capital of France is Paris.", "你好 👋🏼"]:
    ids = encode(text, rules)
    print(repr(text), len(text.encode("utf-8")), len(ids), ids)
    assert decode(ids, vocab) == text
```

Try a sentence of your own. Can you recover the entire sentence even if the list of IDs is as long as the original list of bytes?

## 5. Can I lend you my dictionary?

Take the IDs for *player* from the original run and look them up in both dictionaries. Will Python raise an error? Will we get the same word back?

```python
ids = encode("player", rules)
print(ids)
print(decode(ids, vocab))
print(decode(ids, other_vocab))
```

What would a language model do if we silently changed what one of its input IDs meant?

[Check the worked experiments on the solution checkpoint](https://github.com/danieldavidwang/how-to-train-an-ai-model/blob/part-04-solution/exercises/04-tokenization/solutions.md) · [Return to Part 4](README.md)
