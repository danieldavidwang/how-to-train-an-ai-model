# How to Train an AI Model

If I ask you to finish the sentence *The capital of France is*, you can probably do it without much thought. If I give you a laptop and ask you to teach a computer to do the same thing, where would you start?

I started [this series](https://danieldwang.me/blog/) because I wanted to follow a piece of text all the way from a webpage to a prediction. At some point, reading about it stopped being enough for me. I wanted to build the pieces myself.

**By the end of this series, I hope you'll have built a language model you understand well enough to explain, modify and train yourself.**

This is the programming companion to [my website](https://danieldwang.me/). We'll start with a tokenizer, keep the code we write and gradually build a small language model around it. The first function you'll write is a decoder. Eventually, we'll give our model a few words and use that very function to turn its predictions into its first sentence.

## Where should I start?

If you've written a few Python functions and used lists and dictionaries, you're ready for the first exercise. You can work through the articles without writing any code. You don't need a machine learning background, a GPU or an API key.

| Part | Question | Available now |
| --- | --- | --- |
| 1 | [What is an AI model?](https://danieldwang.me/blog/how-to-train-an-ai-model/) | Article and questions |
| 2 | [Where does the training data come from?](https://danieldwang.me/blog/how-to-train-an-ai-model-part-2/) | Article and questions |
| 3 | [How do we decide what a model should learn from?](https://danieldwang.me/blog/how-to-train-an-ai-model-part-3/) | Article and questions |
| 4 | How does a language model read text? | [Build your own tokenizer](https://github.com/danieldavidwang/how-to-train-an-ai-model/blob/part-04-starter/exercises/04-tokenization/README.md) |
| 5 | What goes in an embedding? | Planned |

The [roadmap](ROADMAP.md) shows how I expect the pieces to fit together. Part 4 is our first programming exercise. Allow about 45–90 minutes. The experiments can wait until you've got a working tokenizer.

## Set up your copy

You'll need Python 3.9 or later. Part 4 uses only the Python standard library. On Windows, you can use `py -3` wherever I use `python3`.

**Want to try it in one file?** Open [part4_starter.py](exercises/04-tokenization/part4_starter.py) and choose **Download raw file** on GitHub. In the folder where you saved it, run `python3 part4_starter.py`. Follow the [four stages](exercises/04-tokenization/README.md) in that file and run it again after each change. The built-in checks stop at the first function you still need to write. For the experiments, import your functions from `part4_starter`. You can copy the four finished functions into `model/tokenizer.py` when you're ready.

**Want to keep building across chapters?** Use Git to keep your copy and run the full test suite.

If you'd like to keep your work on GitHub, [fork the repository](https://github.com/danieldavidwang/how-to-train-an-ai-model/fork) and substitute your fork's URL in the clone command. Otherwise, a local clone is all you need.

```sh
git clone https://github.com/danieldavidwang/how-to-train-an-ai-model.git
cd how-to-train-an-ai-model
git switch -c my-model
python3 --version
python3 -m tests --check-starter
```

You should see four `TODO` messages and “Starter ready.” That means the checks can find all four functions. You haven't implemented any of them yet.

## Build the first component

1. Open the [Part 4 exercise](exercises/04-tokenization/README.md) beside [model/tokenizer.py](model/tokenizer.py). Write your answer in the function body. Keep the name and arguments so the next exercise can use it.
2. Start with `decode`. Try an example by hand before you open the [hints](exercises/04-tokenization/hints.md).
3. From the repository root, run the checks as you go.

```sh
python3 -m tests decode
python3 -m tests merge
python3 -m tests encode
python3 -m tests train
python3 -m tests
```

A `PASS` means the requested checks passed. A `TODO` means a function still raises `NotImplementedError` (exit status 2). An incorrect result or unexpected error fails the check (exit status 1). Use `--check-starter` only to check a fresh starter.

Once all four stages pass, try [changing the training collection](exercises/04-tokenization/experiments.md). Can adding a few copies of *walked* change how we write *player*?

## Check your work without replacing it

The `main` branch contains the starters. The `solutions` branch contains my implementations. Each chapter gets two fixed checkpoints. For Part 4 you can [browse the original starter](https://github.com/danieldavidwang/how-to-train-an-ai-model/tree/part-04-starter) or [compare with my solution](https://github.com/danieldavidwang/how-to-train-an-ai-model/tree/part-04-solution) in your browser.

If you cloned a fork that only has the default branch, fetch the checkpoints from the original repository first. These commands read files from the tags and leave your work in place.

```sh
git fetch https://github.com/danieldavidwang/how-to-train-an-ai-model.git --tags
git show part-04-starter:model/tokenizer.py
git diff part-04-solution -- model/tokenizer.py
```

Prefer to run my version beside yours? From the repository root, choose an unused folder name for a separate checkout.

```sh
git worktree add --detach ../part-04-reference part-04-solution
(cd ../part-04-reference && python3 -m tests)
```

## Keep your model for the next chapter

Save your own work on `my-model` as you go.

```sh
git add model/tokenizer.py
git commit -m "Build my first tokenizer"
```

When the next exercise is available, commit any other edits and check that `git status` is clean. Fetch the new tags as above. Read the next chapter's instructions and compare the two starter tags before bringing in new exercise files. Keep your own implementations under `model/`. You can add another worktree for a fresh copy of a checkpoint at any time.

Found an example that doesn't work the way I described? [Here's how to share it](CONTRIBUTING.md).
