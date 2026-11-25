import unittest

from wordstat import core


class CountTest(unittest.TestCase):
    def test_count_words(self):
        self.assertEqual(core.count("The cat, the hat."), 4)

    def test_count_empty(self):
        self.assertEqual(core.count(""), 0)

    def test_words_lower_case(self):
        self.assertEqual(core.words("A b"), ["a", "b"])


class TopTest(unittest.TestCase):
    def test_top_orders_by_count_then_word(self):
        self.assertEqual(
            core.top("b a b c a d", 3), [("a", 2), ("b", 2), ("c", 1)]
        )

    def test_top_more_than_distinct(self):
        self.assertEqual(core.top("x y x", 10), [("x", 2), ("y", 1)])
        self.assertEqual(core.top("", 5), [])
