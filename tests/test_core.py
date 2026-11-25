import unittest

from decimal import Decimal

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


class LinesTest(unittest.TestCase):
    def test_lines_counts(self):
        for text, n in (("a\nb", 2), ("a\n", 1), ("a\r\nb\rc", 3), ("\n\n", 2),
                        ("", 0), ("a", 1), ("a\r", 1), ("a\r\n", 1), ("\r\n\r\n", 2)):
            self.assertEqual(core.lines(text), n, repr(text))

    def test_lines_only_three_breaks(self):
        for text in ("a b", "a\x85b", "a\fb", "a\vb"):
            self.assertEqual(core.lines(text), 1, repr(text))


class CharsTest(unittest.TestCase):
    def test_chars_counts(self):
        for text, n in (("a\r\nb", 4), ("é", 1), ("é", 2),
                        ("﻿a", 2), ("﻿", 1), ("", 0), ("abc", 3)):
            self.assertEqual(core.chars(text), n, repr(text))


class LongestTest(unittest.TestCase):
    def test_longest(self):
        self.assertEqual(core.longest("The quick brown fox"), ("quick", 5))
        self.assertEqual(core.longest("Quick jumps"), ("quick", 5))
        self.assertEqual(core.longest("a fox's b"), ("fox's", 5))
        self.assertEqual(core.longest("ab 12345"), ("12345", 5))
        self.assertIsNone(core.longest(""))
        self.assertIsNone(core.longest(" ,.\n"))


class AvgTest(unittest.TestCase):
    def test_avg(self):
        self.assertEqual(core.avg("a bb"), Decimal("1.50"))
        self.assertEqual(core.avg("ab"), Decimal("2.00"))
        self.assertEqual(core.avg("a a a a a a a ab"), Decimal("1.13"))
        self.assertEqual(core.avg("fox's"), Decimal("5.00"))
        self.assertEqual(core.avg(""), 0)
        self.assertEqual(core.avg(" ,.\n"), 0)
