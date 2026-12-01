import io
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

from wordstat import cli

SAMPLE = os.path.join(os.path.dirname(__file__), os.pardir, "examples", "sample.txt")
USAGE = "usage: python3 -m wordstat [--json] [--shortest] <file>\n"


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

    def text_file(self, text):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write(text)
        self.addCleanup(os.unlink, f.name)
        return f.name

    def test_cli_usage(self):
        self.assertEqual(self.run_cli(), (2, "", USAGE))
        self.assertEqual(self.run_cli("--shortest"), (2, "", USAGE))
        self.assertEqual(self.run_cli(SAMPLE, SAMPLE), (2, "", USAGE))

    def test_cli_shortest_sample(self):
        self.assertEqual(self.run_cli("--shortest", SAMPLE),
                         (0, "words: 19\nshortest: a (1)\n", ""))

    def test_cli_shortest_tie_first_wins(self):
        self.assertEqual(self.run_cli("--shortest", self.text_file("Dog cat")),
                         (0, "words: 2\nshortest: dog (3)\n", ""))

    def test_cli_shortest_no_words(self):
        for text in ("", " ,.!\n-- \n"):
            with self.subTest(text=text):
                self.assertEqual(self.run_cli("--shortest", self.text_file(text)),
                                 (0, "words: 0\nshortest: - (0)\n", ""))

    def test_cli_shortest_option_after_file(self):
        self.assertEqual(self.run_cli(SAMPLE, "--shortest"),
                         (0, "words: 19\nshortest: a (1)\n", ""))

    def test_cli_shortest_repeated(self):
        self.assertEqual(self.run_cli("--shortest", SAMPLE, "--shortest"),
                         (0, "words: 19\nshortest: a (1)\n", ""))

    def test_cli_unknown_option(self):
        self.assertEqual(self.run_cli("--longest", SAMPLE), (2, "", USAGE))
        self.assertEqual(self.run_cli("--longest"), (2, "", USAGE))

    def test_cli_shortest_with_value(self):
        self.assertEqual(self.run_cli("--shortest=1", SAMPLE), (2, "", USAGE))

    def test_cli_json_sample(self):
        self.assertEqual(self.run_cli("--json", SAMPLE), (0, '{"words": 19}\n', ""))

    def test_cli_json_shortest_sample(self):
        expected = (0, '{"words": 19, "shortest": {"word": "a", "length": 1}}\n', "")
        self.assertEqual(self.run_cli("--shortest", "--json", SAMPLE), expected)
        self.assertEqual(self.run_cli("--json", "--shortest", SAMPLE), expected)

    def test_cli_json_no_words(self):
        for text in ("", " ,.!\n-- \n"):
            with self.subTest(text=text):
                path = self.text_file(text)
                self.assertEqual(self.run_cli("--json", path), (0, '{"words": 0}\n', ""))
                self.assertEqual(self.run_cli("--json", "--shortest", path),
                                 (0, '{"words": 0, "shortest": null}\n', ""))

    def test_cli_json_digit_word_is_string(self):
        self.assertEqual(self.run_cli("--json", "--shortest", self.text_file("abc 7")),
                         (0, '{"words": 2, "shortest": {"word": "7", "length": 1}}\n', ""))

    def test_cli_json_repeated(self):
        self.assertEqual(self.run_cli("--json", "--json", SAMPLE),
                         (0, '{"words": 19}\n', ""))

    def test_cli_json_with_value(self):
        self.assertEqual(self.run_cli("--json=1", SAMPLE), (2, "", USAGE))

    def test_cli_json_error_is_plain_text(self):
        with tempfile.TemporaryDirectory() as d:
            code, out, err = self.run_cli("--json", "--shortest", os.path.join(d, "missing.txt"))
        self.assertEqual((code, out), (1, ""))
        self.assertTrue(err.startswith("wordstat: "), err)

    def test_cli_json_option_after_file(self):
        self.assertEqual(self.run_cli(SAMPLE, "--json"), (0, '{"words": 19}\n', ""))
        self.assertEqual(self.run_cli(SAMPLE, "--shortest", "--json"),
                         (0, '{"words": 19, "shortest": {"word": "a", "length": 1}}\n', ""))
