import io
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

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


SAMPLE = os.path.join(os.path.dirname(__file__), "..", "examples", "sample.txt")


def run_cli(argv):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = cli.main(argv)
    return code, out.getvalue(), err.getvalue()


class TopCliTest(unittest.TestCase):
    def test_cli_top_prints_lines(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("b a b c")
        code, out, _ = run_cli(["--top", "2", f.name])
        os.unlink(f.name)
        self.assertEqual((code, out), (0, "b: 2\na: 1\n"))

    def test_cli_top_sample(self):
        code, out, _ = run_cli(["--top", "3", SAMPLE])
        self.assertEqual((code, out), (0, "the: 4\ndog: 2\nfox: 2\n"))

    def test_cli_top_option_after_file(self):
        code, out, _ = run_cli([SAMPLE, "--top", "1"])
        self.assertEqual((code, out), (0, "the: 4\n"))

    def test_cli_top_equals_form(self):
        code, out, _ = run_cli(["--top=1", SAMPLE])
        self.assertEqual((code, out), (0, "the: 4\n"))

    def test_cli_top_repeated_last_wins(self):
        code, out, _ = run_cli(["--top", "2", "--top", "1", SAMPLE])
        self.assertEqual((code, out), (0, "the: 4\n"))

    def test_cli_top_invalid_n(self):
        for bad in (["--top", "0"], ["--top", "-1"], ["--top", "x"],
                    ["--top", "1.5"], ["--top"]):
            code, out, err = run_cli(bad + [SAMPLE])
            self.assertEqual(code, 2, bad)
            self.assertEqual(out, "", bad)
            self.assertIn("usage", err, bad)

    def test_cli_unknown_option(self):
        code, out, err = run_cli(["--bogus", SAMPLE])
        self.assertEqual((code, out), (2, ""))
        self.assertIn("usage", err)
