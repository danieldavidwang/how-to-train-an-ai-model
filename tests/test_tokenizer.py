"""Part 4. The starter and the reference share these tests."""

import unittest

from model.tokenizer import decode, encode, merge, train

EXAMPLES = ["playing"] * 400 + ["played"] * 350 + ["player"] * 250
BASE = [bytes([i]) for i in range(256)]


class DecodeTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(decode([], BASE), "")

    def test_one_token(self):
        self.assertEqual(decode([256], BASE + [b"play"]), "play")

    def test_spaces(self):
        self.assertEqual(decode([32, 256, 32], BASE + [b"play"]), " play ")

    def test_a_character_split_between_tokens(self):
        vocab = BASE + [b"play", b"\xe4\xbd"]
        self.assertEqual(decode([257, 160], vocab), "你")

    def test_hand_with_a_skin_tone(self):
        ids = [240, 159, 145, 139, 240, 159, 143, 188]
        self.assertEqual(decode(ids, BASE), "👋🏼")


class MergeTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(merge([], (5, 6), 256), [])

    def test_single_id(self):
        before = [5]
        after = merge(before, (5, 6), 256)
        self.assertEqual(after, [5])
        self.assertIsNot(after, before)

    def test_overlaps_from_the_left(self):
        before = [97] * 5
        self.assertEqual(merge(before, (97, 97), 256), [256, 256, 97])
        self.assertEqual(before, [97] * 5)

    def test_final_pair(self):
        self.assertEqual(merge([1, 2, 3], (2, 3), 260), [1, 260])

    def test_order_matters(self):
        self.assertEqual(merge([2, 1], (1, 2), 256), [2, 1])

    def test_repeated_pair(self):
        self.assertEqual(merge([1, 2, 1, 2], (1, 2), 256), [256, 256])


class EncodeTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(encode("", [((97, 98), 256)]), [])

    def test_priority_and_reuse(self):
        # The first rule wins even if its pair occurs later in the text.
        rules = [((98, 99), 256), ((97, 98), 257), ((256, 100), 258)]
        original = rules.copy()
        self.assertEqual(encode("abcd", rules), [97, 258])
        self.assertEqual(rules, original)

    def test_multilingual_whitespace(self):
        self.assertEqual(encode(" 你 ", []), [32, 228, 189, 160, 32])
        self.assertEqual(encode("\té\n", []), [9, 195, 169, 10])

    def test_no_rules(self):
        self.assertEqual(encode("ab", []), [97, 98])

    def test_single_byte(self):
        self.assertEqual(encode("A", [((65, 65), 256)]), [65])


class TrainTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(train([], 4), (BASE, []))

    def test_zero_merges(self):
        self.assertEqual(train(["play"], 0), (BASE, []))

    def test_separate_examples(self):
        self.assertEqual(train(["a", "b", ""], 3), (BASE, []))

    def test_first_pair_wins_tie(self):
        self.assertEqual(train(["xy", "ab"], 1),
                         (BASE + [b"xy"], [((120, 121), 256)]))

    def test_repeated_examples_count(self):
        self.assertEqual(train(["xy", "ab", "ab"], 1),
                         (BASE + [b"ab"], [((97, 98), 256)]))

    def test_stop_early(self):
        self.assertEqual(train(["aaa"], 8),
                         (BASE + [b"aa", b"aaa"], [((97, 97), 256), ((256, 97), 257)]))

    def test_recount_after_every_merge(self):
        for n, target in enumerate([6400, 5400, 4400, 3400, 2800]):
            vocab, rules = train(EXAMPLES, n)
            self.assertEqual(len(vocab), 256 + n)
            self.assertEqual(len(rules), n)
            self.assertEqual(sum(len(encode(w, rules)) for w in EXAMPLES), target)

    def test_unseen_word(self):
        vocab, rules = train(EXAMPLES, 4)
        self.assertEqual(vocab, BASE + [b"pl", b"pla", b"play", b"playe"])
        self.assertEqual(encode("replayed", rules), [114, 101, 259, 100])
        self.assertEqual(len(encode("The capital of France is Paris.", rules)), 31)

    def test_round_trip(self):
        vocab, rules = train(EXAMPLES, 4)
        for text in ["", "replayed", "The capital of France is Paris.",
                     "你好 👋🏼", "  a\nb  ", "こんにちは！안녕하세요！", "café", "e\u0301"]:
            with self.subTest(text=text):
                self.assertEqual(decode(encode(text, rules), vocab), text)
