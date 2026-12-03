import io
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

from wordstat import cli

SAMPLE = os.path.join(os.path.dirname(__file__), "..", "examples", "sample.txt")


class CliTest(unittest.TestCase):
    def test_cli_prints_word_count(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("one two three")
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(cli.main([f.name]), 0)
        os.unlink(f.name)
        self.assertEqual(out.getvalue(), "words: 3\n")

    def run_cli(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = cli.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def test_cli_unique_sample(self):
        self.assertEqual(self.run_cli("--unique", SAMPLE), (0, "words: 19\nunique: 14\n", ""))

    def test_cli_unique_after_file(self):
        self.assertEqual(self.run_cli(SAMPLE, "--unique"), (0, "words: 19\nunique: 14\n", ""))

    def test_cli_unknown_flag(self):
        usage = "usage: python3 -m wordstat [--unique] <file>\n"
        for argv in (["--nope", SAMPLE], [SAMPLE, "--nope"], ["--nope"], ["-u", SAMPLE]):
            with self.subTest(argv=argv):
                self.assertEqual(self.run_cli(*argv), (2, "", usage))

    def test_cli_usage(self):
        self.assertEqual(cli.main([]), 2)
