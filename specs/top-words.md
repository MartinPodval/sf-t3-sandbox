# Spec: top words

- `python3 -m wordstat --top N <file>` prints the N most frequent words of the file (words as
  in `specs/counting.md`, lower-cased), one per line as `<word>: <count>`, and exits 0. It prints
  no `words: <n>` line.
- Order: higher count first; equal counts in alphabetical order.
- If N is larger than the number of distinct words, all of them are printed; an empty file
  prints nothing.
- N must be a positive integer. N of 0, a negative or non-integer N, or a missing N prints a
  usage line to stderr and exits 2.
- Options may come before or after the file, and `--top=N` equals `--top N`. An unknown option
  prints a usage line to stderr and exits 2.
- A repeated `--top` is accepted; the last one wins (`--top 2 --top 3` equals `--top 3`).
