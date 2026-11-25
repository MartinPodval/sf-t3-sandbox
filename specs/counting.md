# Spec: counting

- A **word** is a run of ASCII letters, digits or apostrophes; everything else separates words.
- Words compare lower-cased.
- `python3 -m wordstat <file>` prints `words: <n>`, the number of words in the UTF-8 file, and
  exits 0. With no file argument it prints a usage line to stderr and exits 2; an unreadable
  file, or one that isn't valid UTF-8, prints `wordstat: <error>` to stderr and exits 1.
