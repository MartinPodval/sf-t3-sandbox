import os
import shutil
import subprocess
import sys
import tempfile
import unittest

PR_REPORT = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "pr-report")

# One line, so that pr-report's New column doesn't count these as this module's tests.
TWO_PASSING = ("import unittest\n\n\nclass T(unittest.TestCase):\n"
               "    def test_one(self):\n        pass\n\n    def test_two(self):\n        pass\n")


def row(module, tests, new, passed):
    return "| `tests/%s` | %d | %d | %d | n/a | n/a |" % (module, tests, new, passed)


def total(tests, new, passed):
    return "| **Total** | %d | %d | %d | n/a | n/a |" % (tests, new, passed)


class PrReportTest(unittest.TestCase):
    def report(self, **modules):
        """Run a copy of pr-report on a fixture tests/ package: module name -> source."""
        with tempfile.TemporaryDirectory() as d:
            copy = shutil.copy(PR_REPORT, d)
            os.mkdir(os.path.join(d, "tests"))
            for name, source in dict(modules, __init__="").items():
                data = source if isinstance(source, bytes) else source.encode()
                with open(os.path.join(d, "tests", name + ".py"), "wb") as f:
                    f.write(data)
            done = subprocess.run([sys.executable, copy], capture_output=True, text=True)
        self.assertNotIn("Traceback", done.stderr)
        return done.returncode, done.stdout.splitlines()

    def test_pr_report_prints_test_count(self):
        code, lines = self.report(test_a=TWO_PASSING)
        self.assertEqual(code, 0)
        self.assertIn(total(2, 2, 2), lines)
        self.assertEqual(lines[-1], "tests: 2")

    def test_pr_report_counts_failing_tests(self):
        source = TWO_PASSING.replace("pass\n", "self.fail()\n", 1)
        code, lines = self.report(test_a=source)
        self.assertEqual(code, 1)
        self.assertIn(total(2, 2, 1), lines)
        self.assertEqual(lines[-1], "tests: 2")

    def test_pr_report_counts_skipped_tests(self):
        source = TWO_PASSING.replace("pass\n", "self.skipTest('no')\n", 1)
        code, lines = self.report(test_a=source)
        self.assertEqual(code, 0)
        self.assertIn(row("test_a.py", 2, 2, 2), lines)
        self.assertEqual(lines[-1], "tests: 2")

    def test_pr_report_counts_expected_failures_and_unexpected_successes(self):
        source = TWO_PASSING.replace("    def ", "    @unittest.expectedFailure\n    def ")
        source = source.replace("pass\n", "self.fail()\n", 1)
        code, lines = self.report(test_a=source)
        self.assertEqual(code, 0)
        self.assertIn(row("test_a.py", 2, 2, 2), lines)
        self.assertEqual(lines[-1], "tests: 2")

    def test_pr_report_module_fails_to_import(self):
        code, lines = self.report(test_broken="def (:\n", test_good=TWO_PASSING)
        self.assertEqual(code, 1)
        self.assertIn(row("test_broken.py", 1, 0, 0), lines)
        self.assertIn(row("test_good.py", 2, 2, 2), lines)
        self.assertEqual(lines[-1], "tests: 3")

    def test_pr_report_module_raises_on_import(self):
        for source in ("import no_such_module\n", "raise RuntimeError\n",
                       "raise SystemExit(0)\n", b"x = '\xff'\n"):
            with self.subTest(source=source):
                code, lines = self.report(test_broken=source, test_good=TWO_PASSING)
                self.assertEqual(code, 1)
                self.assertIn(row("test_broken.py", 1, 0, 0), lines)
                self.assertEqual(lines[-1], "tests: 3")
