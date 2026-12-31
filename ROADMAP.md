# Where we're going

The first three articles ask what we'll train a model to predict and which examples we'll give it. Part 4 is where we start writing code. Each new component will live beside the ones you've already built in `model/`.

| Part | Topic | What we'll be able to do | Status |
| --- | --- | --- | --- |
| 1 | [Understanding AI models](https://danieldwang.me/blog/how-to-train-an-ai-model/) | Tell the input, target and learned parameters apart. | Reading available |
| 2 | [Data collection](https://danieldwang.me/blog/how-to-train-an-ai-model-part-2/) | Explain how a passage supplies its own next-token targets. | Reading available |
| 3 | [Data filtering and deduplication](https://danieldwang.me/blog/how-to-train-an-ai-model-part-3/) | Decide which examples to keep and how often to show them. | Reading available |
| 4 | [Tokenization](exercises/04-tokenization/README.md) | Turn unfamiliar text into IDs and recover the exact original bytes. | Programming exercise available |
| 5 | Embeddings | Use each ID to look up a row of numbers that training can change. | Planned |

## After embeddings

Here's the path I have in mind. The order may change as we build and test the model.

- **Neural networks and backpropagation.** Make a prediction, measure the error and work out how to adjust the weights.
- **Attention, transformers and model architecture.** Let each position use the text it has seen so far. Combine those operations into a small language model.
- **Pre-training.** Build input and target sequences with our tokenizer and train on them.
- **Inference and sampling.** Turn the model's scores into choices and decode the resulting IDs into our first sentence.
- **Evaluation.** Find out how the model does on examples we put aside before training.
- **Fine-tuning and deployment.** Adapt the model to a task and use it with its original tokenizer.

Only Part 4 has code today. Future chapters will get their own starter and solution tags so you can compare versions without overwriting your work.
