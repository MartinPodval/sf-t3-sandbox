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


class JsonCliTest(unittest.TestCase):
    write = TopCliTest.write

    def test_cli_json_words(self):
        path = self.write("one two three")
        self.assertEqual(run(["--json", path]), (0, '{"words": 3}\n', ""))

    def test_cli_json_top_sample(self):
        self.assertEqual(run(["--json", "--top", "3", SAMPLE]), (0, (
            '{"words": 19, "top": [{"word": "the", "count": 4}, '
            '{"word": "dog", "count": 2}, {"word": "fox", "count": 2}]}\n'), ""))

    def test_cli_json_option_after_file(self):
        self.assertEqual(
            run([SAMPLE, "--json"]), (0, '{"words": 19}\n', ""))
        self.assertEqual(run([SAMPLE, "--top", "1", "--json"]), (0, (
            '{"words": 19, "top": [{"word": "the", "count": 4}]}\n'), ""))

    def test_cli_json_after_top(self):
        self.assertEqual(run(["--top", "1", "--json", SAMPLE]), (0, (
            '{"words": 19, "top": [{"word": "the", "count": 4}]}\n'), ""))

    def test_cli_json_with_value(self):
        for bad in (["--json=1"], ["--json=x", "--top", "2"]):
            code, out, err = run(bad + [SAMPLE])
            self.assertEqual((code, out), (2, ""), bad)
            self.assertIn("usage", err)

    def test_cli_json_empty_file(self):
        path = self.write("")
        self.assertEqual(run(["--json", path]), (0, '{"words": 0}\n', ""))
        self.assertEqual(
            run(["--json", "--top", "3", path]),
            (0, '{"words": 0, "top": []}\n', ""))

    def test_cli_repeated_options(self):
        self.assertEqual(
            run(["--json", "--json", SAMPLE]), (0, '{"words": 19}\n', ""))
        self.assertEqual(
            run(["--top", "2", "--top", "3", SAMPLE]),
            run(["--top", "3", SAMPLE]))
        self.assertEqual(
            run(["--json", "--top", "2", "--top", "1", "--json", SAMPLE]),
            run(["--json", "--top", "1", SAMPLE]))

    def test_cli_json_error_is_plain_text(self):
        code, out, err = run(["--json", "/nonexistent/x.txt"])
        self.assertEqual((code, out), (1, ""))
        self.assertTrue(err.startswith("wordstat: "))
        self.assertNotIn("{", err)
        for bad in (["--json", "--top", "0"], ["--json", "--top", "x"],
                    ["--json", "--top"]):
            code, out, err = run(bad + [SAMPLE])
            self.assertEqual((code, out), (2, ""), bad)
            self.assertIn("usage", err)
            self.assertNotIn("{", err)
