import unittest

from wordstat import core


class CountTest(unittest.TestCase):
    def test_count_words(self):
        self.assertEqual(core.count("The cat, the hat."), 4)

    def test_count_empty(self):
        self.assertEqual(core.count(""), 0)

    def test_words_lower_case(self):
        self.assertEqual(core.words("A b"), ["a", "b"])

    def test_shortest(self):
        self.assertEqual(core.shortest("three of them"), ("of", 2))
        self.assertEqual(core.shortest("Dog cat"), ("dog", 3))
        self.assertEqual(core.shortest("Foxes Fox's"), ("foxes", 5))
        self.assertEqual(core.shortest("abcd a'b"), ("a'b", 3))
        self.assertIsNone(core.shortest(""))
        self.assertIsNone(core.shortest(" ,.\n"))
