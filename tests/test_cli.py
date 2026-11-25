import io
import os
import tempfile
import unittest
from contextlib import redirect_stdout

from wordstat import cli


class CliTest(unittest.TestCase):
    def test_cli_prints_word_count(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("one two three")
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(cli.main([f.name]), 0)
        os.unlink(f.name)
        self.assertEqual(out.getvalue(), "words: 3\n")

    def test_cli_usage(self):
        self.assertEqual(cli.main([]), 2)
