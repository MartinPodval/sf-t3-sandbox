# Change: character count

Replaces the content of `specs/lines-and-chars.md` with:

```markdown
# Spec: lines and characters

- `python3 -m wordstat --lines <file>` prints `lines: <n>`, the number of lines in the UTF-8
  file, and exits 0. It prints no `words: <n>` line.
- A line ends at `\n`, `\r\n` or `\r`, and a last line without a line break counts too:
  `"a\nb"` has 2 lines, `"a\n"` 1, `"a\r\nb\rc"` 3, `"\n\n"` 2, and an empty file 0.
  Only these three end a line: U+2028, U+0085, `\f`, `\v` and other characters that Python's
  `str.splitlines()` also splits at don't, so `"a\u2028b"` has 1 line.
- `python3 -m wordstat --chars <file>` prints `chars: <n>`, the number of Unicode code points
  in the UTF-8 file, and exits 0. It prints no `words: <n>` line.
- Characters are counted as the file holds them, line breaks included and with no line-ending
  conversion: `"a\r\nb"` has 4, `"é"` (U+00E9) 1, `"e"` followed by U+0301 2, a leading
  byte-order mark (U+FEFF) counts 1, and an empty file has 0.
- The plain output lines come in a fixed order, whatever the order of the options:
  `lines: <n>`, then `chars: <n>`, then the `<word>: <count>` lines of `specs/top-words.md`.
- `--lines` and `--chars` take no value: `--lines=<anything>` or `--chars=<anything>` prints
  the usage line of `specs/json-output.md` to stderr and exits 2. Each may come before or
  after the file, in any order with the other options. A repeated option is the same as one.
- Errors are as `specs/counting.md` says: plain text on stderr, nothing on stdout.
```

It also changes the usage line in `specs/json-output.md` to
`usage: python3 -m wordstat [--json] [--top N] [--lines] [--chars] <file>`.

On `examples/sample.txt`, `--chars` prints `chars: 93`, and `--chars --lines` prints
`lines: 2`, then `chars: 93`.
