# Change: test count in the PR report

Adds the new capability file `specs/pr-report.md` with this content:

```markdown
# Spec: PR report

- `./pr-report` runs every test module `tests/test_*.py`, in name order, and prints the tests
  table of the factory's `reports.md`: one row per module, then a **Total** row.
- After the table, as its last line, it prints `tests: <n>`, where `<n>` is the total number of
  tests it ran: the **Total** row's Tests column.
- A module's Tests column is the number of tests `unittest` ran in it (its `testsRun`), and its
  Passed column is that number less its failures and errors. So a failing test counts in `<n>`
  like a passing one; a skipped test, an expected failure and an unexpected success each count
  as run and passed.
- A test module that fails to import (a `SyntaxError`, an `ImportError`, or any other exception)
  gets a row with 1 test and 0 passed, and the report goes on with the next module.
- It exits 0 when every test passed and 1 otherwise; it prints the table and `tests: <n>` in
  both cases.
- It works from any current directory, and in a copy of the repository that is not a git
  checkout: its New column is then measured against an empty `origin/main`.
```

A directory holding a copy of `pr-report` and a `tests/` package with one module of 2 tests
gives `tests: 2` as the last line.
