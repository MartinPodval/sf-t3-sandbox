# Change: test count in the PR report

Adds the new capability file `specs/pr-report.md` with this content:

```markdown
# Spec: PR report

- `./pr-report` runs every test module `tests/test_*.py`, in name order, and prints the tests
  table of the factory's `reports.md`: one row per module, then a **Total** row.
- After the table, as its last line, it prints `tests: <n>`, where `<n>` is the total number of
  tests it ran: the **Total** row's Tests column.
- It exits 0 when every test passed and 1 otherwise; it prints the table and `tests: <n>` in
  both cases. A failing test counts in `<n>` like a passing one.
- It works from any current directory, and in a copy of the repository that is not a git
  checkout: its New column is then measured against an empty `origin/main`.
```

A directory holding a copy of `pr-report` and a `tests/` package with one module of 2 tests
gives `tests: 2` as the last line.
