# Change: JSON output

Adds the new capability file `specs/json-output.md` with this content:

```markdown
# Spec: JSON output

- `python3 -m wordstat --json <file>` prints the statistics of the file as one JSON object on
  one line, `{"words": <n>}`, where `<n>` is the word count of `specs/counting.md`, and exits 0.
  With `--json`, this object is the only output on stdout: it replaces the `words: <n>` line of
  `specs/counting.md` and the `shortest:` line of `specs/word-lengths.md`.
- With `--shortest` too, the object also has `"shortest"`: `{"word": <word>, "length": <n>}`,
  the word and length of `specs/word-lengths.md` (`"word"` a JSON string, even when it is all
  digits, `"length"` a JSON integer), or `null` for a file with no words.
- The keys come in the order `words`, `shortest`, whatever the order of the options, and the
  object is written as Python's `json.dumps` writes it with its default separators, followed by
  a newline: `{"words": 19, "shortest": {"word": "a", "length": 1}}`.
- A file with no words gives `{"words": 0}`, and with `--shortest` `{"words": 0, "shortest": null}`.
- `--json` takes no value: `--json=<anything>` prints the usage line of `specs/word-lengths.md`
  to stderr and exits 2. It may come before or after the file, in any order with `--shortest`.
  A repeated `--json` is the same as one.
- Errors stay plain text, as `specs/counting.md` says, even with `--json`: a file that can't be
  opened or read prints `wordstat: <error>` to stderr, nothing on stdout, and exits 1. A file
  that isn't valid UTF-8 behaves as it does without `--json`; this spec doesn't change it.
```

It also changes `specs/word-lengths.md`: its usage line becomes
`usage: python3 -m wordstat [--json] [--shortest] <file>`.

On `examples/sample.txt`, `--json` prints `{"words": 19}`, and `--shortest --json` prints
`{"words": 19, "shortest": {"word": "a", "length": 1}}`.
