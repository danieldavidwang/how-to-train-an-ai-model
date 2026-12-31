"""Build your own byte-pair tokenizer. Python 3.9+, no packages required.

Run: python part4_starter.py
Complete one function at a time and rerun the file after each attempt.
When all four checks pass, return to the page for the final experiment.
"""

EXAMPLES = ["playing"] * 400 + ["played"] * 350 + ["player"] * 250


def decode(ids, vocab):
    """Return text. vocab[i] is the sequence of bytes for token i."""
    raise NotImplementedError("Join the pieces before decoding as UTF-8.")


def merge(ids, pair, new_id):
    """Return a fresh list, replacing non-overlapping matches left to right."""
    raise NotImplementedError("How far should you advance after a match?")


def encode(text, rules):
    """Replay the ordered rules. Each entry is ((left_id, right_id), new_id)."""
    raise NotImplementedError("Begin with the UTF-8 bytes. Keep the rules fixed.")


def train(examples, num_merges):
    """Return (vocab, rules). Each example is a separate string.

    Begin with vocab = [bytes([i]) for i in range(256)] and rules = [].
    Count neighbours within each example. Break ties in order of first
    appearance. Recount after each merge. Stop if there are no pairs.
    """
    raise NotImplementedError("Start by trying just one merge.")


# Checks below. You can solve the exercise without editing these.
def expect(label, actual, expected):
    if actual != expected:
        raise AssertionError(f"{label}\n  Expected {expected!r}\n  Received {actual!r}")


def check_decode():
    vocab = [bytes([i]) for i in range(256)] + [b"play", b"\xe4\xbd"]
    expect("Spaces", decode([32, 256, 32], vocab), " play ")
    expect("One character split over two tokens", decode([257, 160], vocab), "你")
    expect("Empty text", decode([], vocab), "")


def check_merge():
    before = [97, 97, 97, 97, 97]
    expect("Overlapping pairs", merge(before, (97, 97), 256), [256, 256, 97])
    expect("Original list", before, [97] * 5)
    expect("Final pair", merge([1, 2, 3], (2, 3), 260), [1, 260])
    expect("Single ID", merge([5], (5, 6), 256), [5])
    expect("Empty list", merge([], (5, 6), 256), [])


def check_encode():
    # The first rule wins even when its pair occurs later in the string.
    rules = [((98, 99), 256), ((97, 98), 257), ((256, 100), 258)]
    expect("Priority and reuse", encode("abcd", rules), [97, 258])
    expect("Spaces and Unicode", encode(" 你 ", []), [32, 228, 189, 160, 32])
    expect("No rules", encode("ab", []), [97, 98])
    expect("Unchanged rules", rules, [((98, 99), 256), ((97, 98), 257), ((256, 100), 258)])


def check_train():
    base = [bytes([i]) for i in range(256)]
    expect("Separate examples", train(["a", "b", ""], 3), (base, []))
    expect("First pair wins a tie", train(["xy", "ab"], 1),
           (base + [b"xy"], [((120, 121), 256)]))
    expect("Stop when no pairs remain", train(["aaa"], 8),
           (base + [b"aa", b"aaa"], [((97, 97), 256), ((256, 97), 257)]))
    for n, target in enumerate([6400, 5400, 4400, 3400, 2800]):
        vocab, rules = train(EXAMPLES, n)
        expect("Vocabulary size", len(vocab), 256 + n)
        expect("Rule count", len(rules), n)
        total = sum(len(encode(word, rules)) for word in EXAMPLES)
        expect(f"Token count after {n} merges", total, target)
    expect("New word", encode("replayed", rules), [114, 101, 259, 100])
    for text in ["replayed", "The capital of France is Paris.", "你好 👋🏼", "  a\nb  "]:
        expect("Round trip", decode(encode(text, rules), vocab), text)


def run_checks():
    for i, check in enumerate([check_decode, check_merge, check_encode, check_train], 1):
        name = check.__name__[6:]
        try:
            check()
        except NotImplementedError as error:
            print(f"Next up ({i}/4): {name}()")
            print("Hint:", error)
            return
        except AssertionError as error:
            print(f"Check {i}/4 failed in {name}().")
            print(error)
            raise SystemExit(1)
        print(f"Passed {i}/4: {name}()")
    print("All four checks passed. Now try adding 300 copies of 'walked'.")


if __name__ == "__main__":
    run_checks()
