# Spec: counting

- A **word** is a run of ASCII letters, digits or apostrophes; everything else separates words.
- Words compare lower-cased.
- `python3 -m wordstat <file>` prints `words: <n>`, the number of words in the UTF-8 file, and
  exits 0. With no file argument it prints a usage line to stderr and exits 2; an unreadable
  file prints `wordstat: <error>` to stderr and exits 1.
- With `--unique`, before or after the file, it prints a second line `unique: <n>`, the number
  of distinct words (`0` for a text with no words).
- An unknown flag (any other argument starting with `-`) prints the usage line to stderr and
  exits 2.
