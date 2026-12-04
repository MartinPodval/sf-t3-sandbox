# Spec: counting

- A **word** is a run of ASCII letters, digits or apostrophes; everything else separates words.
- Words compare lower-cased.
- `python3 -m wordstat <file>` prints `words: <n>`, the number of words in the UTF-8 file, and
  exits 0. With no file argument it prints a usage line to stderr and exits 2; an unreadable
  file prints `wordstat: <error>` to stderr and exits 1.
- `python3 -m wordstat --unique <file>` prints `words: <n>`, then `unique: <n>`, the number of
  distinct words.
- Flags may come before or after the file; an unknown flag prints the usage line to stderr and
  exits 2.
