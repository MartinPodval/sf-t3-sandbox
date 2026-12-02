# Spec: counting

- A **word** is a run of ASCII letters, digits or apostrophes; everything else separates words.
- Words compare lower-cased.
- `python3 -m wordstat <file>` prints `words: <n>`, the number of words in the UTF-8 file, and
  exits 0. With no file argument it prints a usage line to stderr and exits 2; an unreadable
  file prints `wordstat: <error>` to stderr and exits 1.
- `--unique` also prints `unique: <n>` on the line after `words: <n>`: the number of distinct
  words (`0` for a file with no words).
- Flags may come before or after the file. An argument that starts with `-` is a flag; an
  unknown flag prints the usage line to stderr and exits 2.
