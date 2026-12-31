"""A tiny byte-pair tokenizer for How to Train an AI Model, Part 4.

Run with Python 3.9 or later. No packages or model downloads are required.
The training examples are independent strings. No merge can cross examples.
"""

def merge(ids, pair, new_id):
    result = []
    i = 0
    while i < len(ids):
        if i + 1 < len(ids) and (ids[i], ids[i + 1]) == pair:
            result.append(new_id)
            i += 2
        else:
            result.append(ids[i])
            i += 1
    return result


def train(examples, num_merges):
    vocab = [bytes([i]) for i in range(256)]
    rows = [list(text.encode("utf-8")) for text in examples]
    rules = []

    for _ in range(num_merges):
        counts = {}
        for row in rows:
            for i in range(len(row) - 1):
                pair = (row[i], row[i + 1])
                counts[pair] = counts.get(pair, 0) + 1
        if not counts:
            break

        # If counts tie, keep the pair we encountered first.
        pair = max(counts, key=counts.get)
        a, b = pair
        new_id = len(vocab)
        vocab.append(vocab[a] + vocab[b])
        rules.append((pair, new_id))
        rows = [merge(row, pair, new_id) for row in rows]

    return vocab, rules


def encode(text, rules):
    ids = list(text.encode("utf-8"))
    for pair, new_id in rules:
        ids = merge(ids, pair, new_id)
    return ids


def decode(ids, vocab):
    return b"".join(vocab[i] for i in ids).decode("utf-8")


if __name__ == "__main__":
    examples = ["playing"] * 400 + ["played"] * 350 + ["player"] * 250
    vocab, rules = train(examples, 4)

    for (a, b), new_id in rules:
        print(new_id, vocab[a], "+", vocab[b], "=", vocab[new_id])

    for text in ["replayed", "The capital of France is Paris.", "你好 👋🏼"]:
        ids = encode(text, rules)
        print(text, ids)
        assert decode(ids, vocab) == text
