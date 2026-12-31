"""Your byte-level BPE tokenizer for Part 4.

Work from top to bottom. Change the body of each function and keep
its signature. Run python3 -m tests from the root of the repository.
"""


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
