# Spec: counting

- A **word** is a run of ASCII letters, digits or apostrophes; everything else separates words.
- Words compare lower-cased.
- `python3 -m wordstat <file>` prints `words: <n>`, the number of words in the UTF-8 file, and
  exits 0. With no file argument it prints a usage line to stderr and exits 2; an unreadable
  file prints `wordstat: <error>` to stderr and exits 1.
- `--unique`, before or after the file, also prints `unique: <n>` on the next line, the number
  of distinct words (`0` for a text with no words).
- An argument starting with `-` other than `--unique` is an unknown flag: the usage line goes to
  stderr and the exit code is 2.
