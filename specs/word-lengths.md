# Spec: word lengths

- A word's **length** is its number of characters, apostrophes and digits included
  (words as in `specs/counting.md`): `fox's` has length 5.
- `python3 -m wordstat --shortest <file>` prints `words: <n>` (as `specs/counting.md` says),
  then `shortest: <word> (<n>)`, the shortest word of the file, lower-cased, and its length,
  and exits 0.
- Of several words with the smallest length, the first in the file wins: `"Dog cat"` gives
  `shortest: dog (3)`.
- A file with no words (an empty file, or one with only separators) prints `words: 0` and then
  `shortest: - (0)`, and exits 0.
- Options may come before or after the file. A repeated `--shortest` is the same as one.
  An unknown option, `--shortest=<anything>`, or a missing or second file argument prints
  `usage: python3 -m wordstat [--json] [--shortest] <file>` to stderr and exits 2.
- Errors are as `specs/counting.md` says: plain text on stderr, nothing on stdout.
