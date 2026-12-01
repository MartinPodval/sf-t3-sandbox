# Spec: counting

- A **word** is a run of ASCII letters, digits or apostrophes; everything else separates words.
- Words compare lower-cased.
- `python3 -m wordstat <file>` prints `words: <n>`, the number of words in the UTF-8 file, and
  exits 0. With no file argument it prints the usage line of `specs/word-lengths.md` to stderr
  and exits 2; an unreadable file prints `wordstat: <error>` to stderr and exits 1.
