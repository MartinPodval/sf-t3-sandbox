# Spec: lines and characters

- `python3 -m wordstat --lines <file>` prints `lines: <n>`, the number of lines in the UTF-8
  file, and exits 0. It prints no `words: <n>` line.
- A line ends at `\n`, `\r\n` or `\r`, and a last line without a line break counts too:
  `"a\nb"` has 2 lines, `"a\n"` 1, `"a\r\nb\rc"` 3, `"\n\n"` 2, and an empty file 0.
- With `--top N` too, the `lines: <n>` line comes first, then the `<word>: <count>` lines of
  `specs/top-words.md`.
- `--lines` takes no value: `--lines=<anything>` prints the usage line to stderr and exits 2.
  It may come before or after the file, in any order with the other options. A repeated
  `--lines` is the same as one.
- Errors are as `specs/counting.md` says: plain text on stderr, nothing on stdout.
