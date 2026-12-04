import unittest

from wordstat import core


class CountTest(unittest.TestCase):
    def test_count_words(self):
        self.assertEqual(core.count("The cat, the hat."), 4)

    def test_count_empty(self):
        self.assertEqual(core.count(""), 0)

    def test_unique_words(self):
        self.assertEqual(core.unique("The cat, the CAT's hat."), 4)

    def test_unique_no_words(self):
        self.assertEqual(core.unique(""), 0)
        self.assertEqual(core.unique(" ., !\n"), 0)

    def test_words_lower_case(self):
        self.assertEqual(core.words("A b"), ["a", "b"])
