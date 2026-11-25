# Change: JSON output

Adds a new capability file, `specs/json-output.md`, with this content:

```markdown
# Spec: JSON output

- `python3 -m wordstat --json <file>` prints the statistics of the file as one JSON object,
  `{"words": <n>}`, where `<n>` is the word count of `specs/counting.md`, and exits 0. An empty
  file gives `{"words": 0}`. With `--json`, this object is the only output on stdout: it replaces
  the `words: <n>` line of `specs/counting.md` and the `<word>: <count>` lines of
  `specs/top-words.md`.
- With `--top N` too, the object also has `"top"`: a list of `{"word": <word>, "count": <n>}`
  objects holding the same words, counts and order as `specs/top-words.md`, e.g.
  `{"words": 19, "top": [{"word": "the", "count": 4}, {"word": "dog", "count": 2}]}`. An empty
  file gives `"top": []`. Each `"word"` is a JSON string, even when it is all digits (`"42"`),
  and each `"count"` is a JSON integer.
- Keys appear in the order shown: `words` first, then `top`. Without `--top` there is no `top` key.
- The object is printed on one line, as Python's `json.dumps` writes it with its default
  separators, and ends in a newline.
- `--json` takes no value: `--json=<anything>` prints a usage line to stderr and exits 2. It may
  come before or after the file, and may be given with or without `--top`, in either order.
  A repeated `--json` is the same as one.
- Errors stay as `specs/counting.md` and `specs/top-words.md` say: plain text on stderr with
  exit 1 or 2, never JSON, and nothing on stdout.
- The usage line, for every usage error, is `usage: python3 -m wordstat [--json] [--top N] <file>`.
```

On `examples/sample.txt`, `--json --top 3` prints
`{"words": 19, "top": [{"word": "the", "count": 4}, {"word": "dog", "count": 2}, {"word": "fox", "count": 2}]}`.
