# Spec: word lengths

- A word's **length** is its number of characters, apostrophes and digits included
  (words as in `specs/counting.md`): `fox's` has length 5.
- `python3 -m wordstat --longest <file>` prints `longest: <word> (<n>)`, the longest word of the
  file, lower-cased, and its length, and exits 0. It prints no `words: <n>` line.
- Of several words with the greatest length, the first in the file wins: `"Quick jumps"` gives
  `longest: quick (5)`.
- A file with no words (an empty file, or one with only separators) prints `longest: (none)`.
- The plain output lines come in a fixed order, whatever the order of the options:
  `lines: <n>`, `chars: <n>`, `longest: <word> (<n>)`, then the `<word>: <count>` lines of
  `specs/top-words.md`.
- `--longest` takes no value: `--longest=<anything>` prints the usage line of
  `specs/json-output.md` to stderr and exits 2. It may come before or after the file, in any
  order with the other options. A repeated `--longest` is the same as one.
- Errors are as `specs/counting.md` says: plain text on stderr, nothing on stdout.
