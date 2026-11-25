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


JSON_USAGE = "usage: python3 -m wordstat [--json] [--top N] [--lines] [--chars] [--longest] [--avg] <file>\n"
SAMPLE_JSON_TOP3 = ('{"words": 19, "top": [{"word": "the", "count": 4}, '
                    '{"word": "dog", "count": 2}, {"word": "fox", "count": 2}]}\n')


def temp_file(text):
    f = tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False)
    f.write(text)
    f.close()
    return f.name


class JsonCliTest(unittest.TestCase):
    def run_on(self, text, *opts):
        path = temp_file(text)
        try:
            return run_cli(list(opts) + [path])
        finally:
            os.unlink(path)

    def test_cli_json_words(self):
        self.assertEqual(self.run_on("one two three", "--json"),
                         (0, '{"words": 3}\n', ""))

    def test_cli_json_top_sample(self):
        self.assertEqual(run_cli(["--json", "--top", "3", SAMPLE]),
                         (0, SAMPLE_JSON_TOP3, ""))

    def test_cli_json_only_output(self):
        for opts in (["--json"], ["--json", "--top", "2"]):
            code, out, _ = run_cli(opts + [SAMPLE])
            self.assertEqual(code, 0)
            self.assertEqual(out.count("\n"), 1)
            self.assertTrue(out.startswith("{") and out.endswith("}\n"))
            self.assertNotIn("words:", out)
            self.assertNotIn("the: 4", out)

    def test_cli_json_digit_word(self):
        code, out, _ = self.run_on("42", "--json", "--top", "1")
        self.assertEqual((code, out),
                         (0, '{"words": 1, "top": [{"word": "42", "count": 1}]}\n'))

    def test_cli_json_usage_line(self):
        for argv in ([], ["--json"], ["--top", "0", "x"], ["--bogus", "x"]):
            code, out, err = run_cli(argv)
            self.assertEqual((code, out, err), (2, "", JSON_USAGE))

    def test_cli_json_option_after_file(self):
        self.assertEqual(run_cli([SAMPLE, "--json", "--top", "3"]),
                         (0, SAMPLE_JSON_TOP3, ""))

    def test_cli_json_after_top(self):
        self.assertEqual(run_cli(["--top", "3", "--json", SAMPLE]),
                         (0, SAMPLE_JSON_TOP3, ""))

    def test_cli_json_with_value(self):
        code, out, err = run_cli(["--json=1", SAMPLE])
        self.assertEqual((code, out, err), (2, "", JSON_USAGE))

    def test_cli_json_empty_file(self):
        self.assertEqual(self.run_on("", "--json"), (0, '{"words": 0}\n', ""))
        self.assertEqual(self.run_on("", "--json", "--top", "3"),
                         (0, '{"words": 0, "top": []}\n', ""))

    def test_cli_json_repeated(self):
        self.assertEqual(run_cli(["--json", "--json", SAMPLE]),
                         run_cli(["--json", SAMPLE]))

    def test_cli_json_error_is_plain_text(self):
        code, out, err = run_cli(["--json", "/nonexistent/nope.txt"])
        self.assertEqual((code, out), (1, ""))
        self.assertTrue(err.startswith("wordstat: "))
        code, out, err = run_cli(["--json", "--top", "0", SAMPLE])
        self.assertEqual((code, out, err), (2, "", JSON_USAGE))


class LinesCliTest(unittest.TestCase):
    def test_cli_lines_sample(self):
        self.assertEqual(run_cli(["--lines", SAMPLE]), (0, "lines: 2\n", ""))

    def test_cli_lines_with_top(self):
        self.assertEqual(run_cli(["--top", "1", "--lines", SAMPLE]),
                         (0, "lines: 2\nthe: 4\n", ""))
        self.assertEqual(run_cli(["--lines", "--top", "1", SAMPLE]),
                         (0, "lines: 2\nthe: 4\n", ""))

    def test_cli_lines_option_after_file(self):
        self.assertEqual(run_cli([SAMPLE, "--lines"]), (0, "lines: 2\n", ""))

    def test_cli_lines_with_value(self):
        self.assertEqual(run_cli(["--lines=1", SAMPLE]), (2, "", JSON_USAGE))

    def test_cli_lines_repeated(self):
        self.assertEqual(run_cli(["--lines", "--lines", SAMPLE]),
                         run_cli(["--lines", SAMPLE]))

    def test_cli_lines_no_break_variants(self):
        path = temp_file("")
        try:
            with open(path, "wb") as f:
                f.write(b"a\r\nb\rc")
            self.assertEqual(run_cli(["--lines", path]), (0, "lines: 3\n", ""))
        finally:
            os.unlink(path)

    def test_cli_invalid_utf8(self):
        with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as f:
            f.write(b"\xff\xfe bad")
        try:
            for opts in ([], ["--lines"]):
                code, out, err = run_cli(opts + [f.name])
                self.assertEqual((code, out), (1, ""), opts)
                self.assertTrue(err.startswith("wordstat: "), opts)
                self.assertNotIn("Traceback", err)
        finally:
            os.unlink(f.name)


class CharsCliTest(unittest.TestCase):
    def test_cli_chars_sample(self):
        self.assertEqual(run_cli(["--chars", SAMPLE]), (0, "chars: 93\n", ""))

    def test_cli_chars_crlf_file(self):
        path = temp_file("")
        try:
            with open(path, "wb") as f:
                f.write(b"a\r\nb")
            self.assertEqual(run_cli(["--chars", path]), (0, "chars: 4\n", ""))
        finally:
            os.unlink(path)

    def test_cli_lines_chars_order(self):
        for opts in (["--chars", "--lines"], ["--lines", "--chars"]):
            self.assertEqual(run_cli(opts + [SAMPLE]),
                             (0, "lines: 2\nchars: 93\n", ""), opts)

    def test_cli_chars_with_top(self):
        self.assertEqual(run_cli(["--top", "1", "--chars", "--lines", SAMPLE]),
                         (0, "lines: 2\nchars: 93\nthe: 4\n", ""))

    def test_cli_chars_option_after_file(self):
        self.assertEqual(run_cli([SAMPLE, "--chars"]), (0, "chars: 93\n", ""))

    def test_cli_chars_with_value(self):
        self.assertEqual(run_cli(["--chars=1", SAMPLE]), (2, "", JSON_USAGE))

    def test_cli_chars_repeated(self):
        self.assertEqual(run_cli(["--chars", "--chars", SAMPLE]),
                         run_cli(["--chars", SAMPLE]))

    def test_cli_chars_error_is_plain_text(self):
        code, out, err = run_cli(["--chars", "/nonexistent/nope.txt"])
        self.assertEqual((code, out), (1, ""))
        self.assertTrue(err.startswith("wordstat: "))
        with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as f:
            f.write(b"\xff\xfe bad")
        try:
            code, out, err = run_cli(["--chars", f.name])
            self.assertEqual((code, out), (1, ""))
            self.assertTrue(err.startswith("wordstat: "))
        finally:
            os.unlink(f.name)


class JsonLinesCharsCliTest(unittest.TestCase):
    def test_cli_json_lines(self):
        self.assertEqual(run_cli(["--json", "--lines", SAMPLE]),
                         (0, '{"words": 19, "lines": 2}\n', ""))

    def test_cli_json_chars(self):
        self.assertEqual(run_cli(["--json", "--chars", SAMPLE]),
                         (0, '{"words": 19, "chars": 93}\n', ""))

    def test_cli_json_lines_chars_top_sample(self):
        self.assertEqual(
            run_cli(["--json", "--lines", "--chars", "--top", "2", SAMPLE]),
            (0, '{"words": 19, "lines": 2, "chars": 93, "top": [{"word": "the", '
                '"count": 4}, {"word": "dog", "count": 2}]}\n', ""))

    def test_cli_json_key_order(self):
        expected = run_cli(["--json", "--lines", "--chars", "--top", "2", SAMPLE])
        self.assertEqual(expected[0], 0)
        for opts in (["--chars", "--top", "2", "--json", "--lines"],
                     ["--top", "2", "--chars", "--lines", "--json"],
                     ["--lines", "--json", "--top", "2", "--chars"]):
            self.assertEqual(run_cli(opts + [SAMPLE]), expected, opts)
        self.assertEqual(run_cli([SAMPLE, "--chars", "--json", "--top", "2", "--lines"]),
                         expected)

    def test_cli_json_lines_chars_empty_file(self):
        path = temp_file("")
        try:
            self.assertEqual(run_cli(["--json", "--lines", "--chars", path]),
                             (0, '{"words": 0, "lines": 0, "chars": 0}\n', ""))
        finally:
            os.unlink(path)

    def test_cli_json_lines_chars_only_output(self):
        code, out, err = run_cli(["--json", "--lines", "--chars", SAMPLE])
        self.assertEqual(code, 0)
        self.assertNotIn("lines:", out)
        self.assertNotIn("chars:", out)
        self.assertEqual(out.count("\n"), 1)

    def test_cli_json_lines_error_is_plain_text(self):
        opts = ["--json", "--lines", "--chars"]
        code, out, err = run_cli(opts + ["/nonexistent/nope.txt"])
        self.assertEqual((code, out), (1, ""))
        self.assertTrue(err.startswith("wordstat: "))
        with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as f:
            f.write(b"\xff\xfe bad")
        try:
            code, out, err = run_cli(opts + [f.name])
            self.assertEqual((code, out), (1, ""))
            self.assertTrue(err.startswith("wordstat: "))
        finally:
            os.unlink(f.name)


class LongestCliTest(unittest.TestCase):
    def run_text(self, text, args):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, newline="") as f:
            f.write(text)
        try:
            return run_cli(args + [f.name])
        finally:
            os.unlink(f.name)

    def test_cli_longest_sample(self):
        self.assertEqual(run_cli(["--longest", SAMPLE]), (0, "longest: sleeps (6)\n", ""))

    def test_cli_longest_tie_first_wins(self):
        self.assertEqual(self.run_text("Quick jumps", ["--longest"]),
                         (0, "longest: quick (5)\n", ""))

    def test_cli_longest_no_words(self):
        for text in ("", " \n,.;\n"):
            self.assertEqual(self.run_text(text, ["--longest"]),
                             (0, "longest: (none)\n", ""), repr(text))

    def test_cli_longest_order(self):
        code, out, _ = run_cli(["--top", "1", "--longest", "--chars", "--lines", SAMPLE])
        self.assertEqual((code, out),
                         (0, "lines: 2\nchars: 93\nlongest: sleeps (6)\nthe: 4\n"))
        code, out, _ = run_cli(["--top", "1", "--chars", "--longest", SAMPLE])
        self.assertEqual((code, out), (0, "chars: 93\nlongest: sleeps (6)\nthe: 4\n"))

    def test_cli_longest_option_after_file(self):
        self.assertEqual(run_cli([SAMPLE, "--longest"]), (0, "longest: sleeps (6)\n", ""))

    def test_cli_longest_with_value(self):
        self.assertEqual(run_cli(["--longest=1", SAMPLE]), (2, "", JSON_USAGE))

    def test_cli_longest_repeated(self):
        self.assertEqual(run_cli(["--longest", SAMPLE, "--longest"]),
                         (0, "longest: sleeps (6)\n", ""))

    def test_cli_longest_error_is_plain_text(self):
        code, out, err = run_cli(["--longest", "/nonexistent/file.txt"])
        self.assertEqual((code, out), (1, ""))
        self.assertTrue(err.startswith("wordstat: "))


class AvgCliTest(unittest.TestCase):
    def run_text(self, text, args):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write(text)
        try:
            return run_cli(args + [f.name])
        finally:
            os.unlink(f.name)

    def test_cli_avg_sample(self):
        self.assertEqual(run_cli(["--avg", SAMPLE]), (0, "avg: 3.68\n", ""))

    def test_cli_avg_two_decimals(self):
        self.assertEqual(self.run_text("ab", ["--avg"]), (0, "avg: 2.00\n", ""))
        self.assertEqual(self.run_text("abcdefghijkl", ["--avg"]), (0, "avg: 12.00\n", ""))

    def test_cli_avg_rounds_half_up(self):
        self.assertEqual(self.run_text("a a a a a a a ab", ["--avg"]), (0, "avg: 1.13\n", ""))

    def test_cli_avg_no_words(self):
        for text in ("", " \n,.;\n"):
            self.assertEqual(self.run_text(text, ["--avg"]), (0, "avg: 0.00\n", ""), repr(text))

    def test_cli_avg_order(self):
        code, out, _ = run_cli(["--top", "1", "--avg", "--longest", "--chars", "--lines", SAMPLE])
        self.assertEqual((code, out),
                         (0, "lines: 2\nchars: 93\nlongest: sleeps (6)\navg: 3.68\nthe: 4\n"))

    def test_cli_avg_option_after_file(self):
        self.assertEqual(run_cli([SAMPLE, "--avg"]), (0, "avg: 3.68\n", ""))

    def test_cli_avg_with_value(self):
        self.assertEqual(run_cli(["--avg=1", SAMPLE]), (2, "", JSON_USAGE))

    def test_cli_avg_repeated(self):
        self.assertEqual(run_cli(["--avg", SAMPLE, "--avg"]), (0, "avg: 3.68\n", ""))

    def test_cli_avg_error_is_plain_text(self):
        code, out, err = run_cli(["--avg", "/nonexistent/file.txt"])
        self.assertEqual((code, out), (1, ""))
        self.assertTrue(err.startswith("wordstat: "))


SAMPLE_JSON_LENGTHS = ('{"words": 19, "longest": {"word": "sleeps", "length": 6}, "avg": 3.68, '
                       '"top": [{"word": "the", "count": 4}, {"word": "dog", "count": 2}]}\n')


class JsonWordLengthsCliTest(unittest.TestCase):
    def run_text(self, text, *opts):
        path = temp_file(text)
        try:
            return run_cli(list(opts) + [path])
        finally:
            os.unlink(path)

    def test_cli_json_longest_avg_sample(self):
        self.assertEqual(run_cli(["--json", "--longest", "--avg", "--top", "2", SAMPLE]),
                         (0, SAMPLE_JSON_LENGTHS, ""))

    def test_cli_json_longest(self):
        self.assertEqual(run_cli(["--json", "--longest", SAMPLE]),
                         (0, '{"words": 19, "longest": {"word": "sleeps", "length": 6}}\n', ""))
        self.assertEqual(run_cli([SAMPLE, "--longest", "--json"]),
                         run_cli(["--json", "--longest", SAMPLE]))
        self.assertEqual(self.run_text("a 12345 bb", "--json", "--longest"),
                         (0, '{"words": 3, "longest": {"word": "12345", "length": 5}}\n', ""))

    def test_cli_json_avg(self):
        cases = [("a a a a a a a ab", "1.13"), ("abc abcd", "3.5"), ("ab", "2.0"),
                 ("aaa aaa aaa aaaa aaaa aaaa aaaa aaaa aaaa aaaa", "3.7")]
        for text, expected in cases:
            self.assertEqual(self.run_text(text, "--json", "--avg"),
                             (0, '{"words": %d, "avg": %s}\n' % (len(text.split()), expected), ""))
        self.assertEqual(run_cli(["--json", "--avg", SAMPLE]),
                         (0, '{"words": 19, "avg": 3.68}\n', ""))

    def test_cli_json_word_lengths_no_words(self):
        for text in ("", " ,. \n"):
            self.assertEqual(self.run_text(text, "--json", "--longest", "--avg"),
                             (0, '{"words": 0, "longest": null, "avg": 0.0}\n', ""))

    def test_cli_json_key_order_lengths(self):
        code, out, err = run_cli(["--top", "1", "--avg", "--longest", "--chars", "--lines",
                                  "--json", SAMPLE])
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(out, '{"words": 19, "lines": 2, "chars": 93, '
                              '"longest": {"word": "sleeps", "length": 6}, "avg": 3.68, '
                              '"top": [{"word": "the", "count": 4}]}\n')

    def test_cli_json_only_given_keys(self):
        self.assertNotIn('"longest"', run_cli(["--json", "--avg", SAMPLE])[1])
        self.assertNotIn('"avg"', run_cli(["--json", "--longest", SAMPLE])[1])

    def test_cli_json_word_lengths_error_is_plain_text(self):
        code, out, err = run_cli(["--json", "--longest", "--avg", "/nonexistent/nope.txt"])
        self.assertEqual((code, out), (1, ""))
        self.assertTrue(err.startswith("wordstat: "))
