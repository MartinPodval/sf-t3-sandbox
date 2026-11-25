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


def run(argv):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = cli.main(argv)
    return code, out.getvalue(), err.getvalue()


class TopCliTest(unittest.TestCase):
    def write(self, text):
        f = tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False)
        f.write(text)
        f.close()
        self.addCleanup(os.unlink, f.name)
        return f.name

    def test_cli_top_prints_lines(self):
        path = self.write("b a b c")
        self.assertEqual(run(["--top", "2", path]), (0, "b: 2\na: 1\n", ""))

    def test_cli_top_sample(self):
        self.assertEqual(
            run(["--top", "3", SAMPLE]), (0, "the: 4\ndog: 2\nfox: 2\n", ""))

    def test_cli_top_option_after_file(self):
        self.assertEqual(
            run([SAMPLE, "--top", "1"]), (0, "the: 4\n", ""))

    def test_cli_top_equals_form(self):
        self.assertEqual(run(["--top=1", SAMPLE]), (0, "the: 4\n", ""))

    def test_cli_top_invalid_n(self):
        for bad in (["--top", "0"], ["--top", "-1"], ["--top", "x"],
                    ["--top", "1.5"], ["--top"]):
            code, out, err = run(bad + [SAMPLE])
            self.assertEqual((code, out), (2, ""), bad)
            self.assertIn("usage", err)

    def test_cli_unknown_option(self):
        code, out, err = run(["--bogus", SAMPLE])
        self.assertEqual((code, out), (2, ""))
        self.assertIn("usage", err)
