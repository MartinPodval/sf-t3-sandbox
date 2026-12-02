import io
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

from wordstat import cli

SAMPLE = os.path.join(os.path.dirname(__file__), "..", "examples", "sample.txt")
USAGE = "usage: python3 -m wordstat [--unique] <file>\n"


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

    def test_cli_unique_sample(self):
        for argv in (["--unique", SAMPLE], [SAMPLE, "--unique"]):
            with self.subTest(argv=argv):
                out = io.StringIO()
                with redirect_stdout(out):
                    self.assertEqual(cli.main(argv), 0)
                self.assertEqual(out.getvalue(), "words: 19\nunique: 14\n")

    def test_cli_unknown_flag(self):
        for argv in (["--nope", SAMPLE], [SAMPLE, "--nope"], ["-u", SAMPLE], ["--nope"]):
            with self.subTest(argv=argv):
                out, err = io.StringIO(), io.StringIO()
                with redirect_stdout(out), redirect_stderr(err):
                    self.assertEqual(cli.main(argv), 2)
                self.assertEqual(out.getvalue(), "")
                self.assertEqual(err.getvalue(), USAGE)

    def test_cli_unique_without_file(self):
        err = io.StringIO()
        with redirect_stderr(err):
            self.assertEqual(cli.main(["--unique"]), 2)
        self.assertEqual(err.getvalue(), USAGE)
