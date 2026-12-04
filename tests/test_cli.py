import io
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

from wordstat import cli

SAMPLE = os.path.join(os.path.dirname(__file__), os.pardir, "examples", "sample.txt")


def run(argv):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = cli.main(argv)
    return code, out.getvalue(), err.getvalue()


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
        self.assertEqual(run(["--unique", SAMPLE]), (0, "words: 19\nunique: 14\n", ""))

    def test_cli_unique_after_file(self):
        self.assertEqual(run([SAMPLE, "--unique"]), (0, "words: 19\nunique: 14\n", ""))

    def test_cli_unknown_flag(self):
        for argv in (["--nope", SAMPLE], [SAMPLE, "--nope"], ["--unique", "-x", SAMPLE]):
            with self.subTest(argv=argv):
                code, out, err = run(argv)
                self.assertEqual((code, out), (2, ""))
                self.assertTrue(err.startswith("usage: "), err)

    def test_cli_unique_without_file(self):
        code, out, err = run(["--unique"])
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("usage: "), err)
