# Change: mean word length

Replaces the content of `specs/word-lengths.md` with:

```markdown
# Spec: word lengths

- A word's **length** is its number of characters, apostrophes and digits included
  (words as in `specs/counting.md`): `fox's` has length 5.
- `python3 -m wordstat --longest <file>` prints `longest: <word> (<n>)`, the longest word of the
  file, lower-cased, and its length, and exits 0. It prints no `words: <n>` line.
- Of several words with the greatest length, the first in the file wins: `"Quick jumps"` gives
  `longest: quick (5)`.
- `python3 -m wordstat --avg <file>` prints `avg: <x.xx>`, the mean word length, and exits 0. It
  prints no `words: <n>` line. The mean has as many integer digits as it needs and exactly two
  decimals: a mean of 12 prints `avg: 12.00`.
- The mean is the exact value of (sum of the word lengths) / (number of words), rounded half up
  to two decimals and always printed with two: `"a bb"` gives `avg: 1.50`, `"ab"` gives
  `avg: 2.00`, and `"a a a a a a a ab"` (9 / 8 = 1.125) gives `avg: 1.13`, not the `1.12` of
  Python's `"%.2f" % 1.125`.
- A file with no words (an empty file, or one with only separators) exits 0: `--longest` prints
  `longest: (none)`, and `--avg` prints `avg: 0.00`. Each option prints only its own line.
- The plain output lines come in a fixed order, whatever the order of the options:
  `lines: <n>`, `chars: <n>`, `longest: <word> (<n>)`, `avg: <x.xx>`, then the
  `<word>: <count>` lines of `specs/top-words.md`.
- `--longest` and `--avg` take no value: `--longest=<anything>` or `--avg=<anything>` prints the
  usage line of `specs/json-output.md` to stderr and exits 2. Each may come before or after the
  file, in any order with the other options. A repeated option is the same as one.
- Errors are as `specs/counting.md` says: plain text on stderr, nothing on stdout.
```

It also changes two existing specs:
- `specs/json-output.md`: the usage line becomes
  `usage: python3 -m wordstat [--json] [--top N] [--lines] [--chars] [--longest] [--avg] <file>`.
- `specs/lines-and-chars.md`: its order bullet ends with "then the `longest:` and `avg:` lines
  of `specs/word-lengths.md`, then the `<word>: <count>` lines of `specs/top-words.md`".

On `examples/sample.txt` (19 words, total word length 70), `--avg` prints `avg: 3.68`, and
`--avg --top 1 --longest --chars` prints `chars: 93`, `longest: sleeps (6)`, `avg: 3.68`, then
`the: 4`.
