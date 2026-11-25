# Change: word lengths in JSON output

Replaces the content of `specs/json-output.md` with:

```markdown
# Spec: JSON output

- `python3 -m wordstat --json <file>` prints the statistics of the file as one JSON object,
  `{"words": <n>}`, where `<n>` is the word count of `specs/counting.md`, and exits 0. An empty
  file gives `{"words": 0}`. With `--json`, this object is the only output on stdout: it replaces
  the `words: <n>` line of `specs/counting.md`, the `lines: <n>` and `chars: <n>` lines of
  `specs/lines-and-chars.md`, the `longest:` and `avg:` lines of `specs/word-lengths.md`, and
  the `<word>: <count>` lines of `specs/top-words.md`.
- With `--lines` too, the object also has `"lines"`, the line count of
  `specs/lines-and-chars.md`; with `--chars`, it has `"chars"`, the character count of that
  spec. Both are JSON integers, and an empty file gives 0 for each, e.g.
  `{"words": 19, "lines": 2, "chars": 93}`.
- With `--longest` too, the object also has `"longest"`: `{"word": <word>, "length": <n>}`, the
  word and length of `specs/word-lengths.md` (`"word"` a JSON string, even when it is all
  digits, `"length"` a JSON integer), or `null` for a file with no words.
- With `--avg` too, the object also has `"avg"`: the mean of `specs/word-lengths.md`, rounded
  half up to two decimals as that spec says, as a JSON number written as `json.dumps` writes
  that Python float: `3.68`, `1.13` for 1.125, `3.7` for 3.70, `2.0` for 2.00, and `0.0` for a
  file with no words.
- With `--top N` too, the object also has `"top"`: a list of `{"word": <word>, "count": <n>}`
  objects holding the same words, counts and order as `specs/top-words.md`, e.g.
  `{"words": 19, "top": [{"word": "the", "count": 4}, {"word": "dog", "count": 2}]}`. An empty
  file gives `"top": []`. Each `"word"` is a JSON string, even when it is all digits (`"42"`),
  and each `"count"` is a JSON integer.
- Keys appear in this order, whatever the order of the options: `words`, `lines`, `chars`,
  `longest`, `avg`, `top`. `words` is always there; each other key is there only when its
  option is given.
- The object is printed on one line, as Python's `json.dumps` writes it with its default
  separators, and ends in a newline.
- `--json` takes no value: `--json=<anything>` prints a usage line to stderr and exits 2. It may
  come before or after the file, and may be given with or without the other options, in any
  order. A repeated `--json` is the same as one.
- Errors stay as `specs/counting.md`, `specs/top-words.md`, `specs/lines-and-chars.md` and
  `specs/word-lengths.md` say: plain text on stderr with exit 1 or 2, never JSON, and nothing on
  stdout.
- The usage line, for every usage error, is
  `usage: python3 -m wordstat [--json] [--top N] [--lines] [--chars] [--longest] [--avg] <file>`.
```

On `examples/sample.txt`, `--json --longest --avg --top 2` prints
`{"words": 19, "longest": {"word": "sleeps", "length": 6}, "avg": 3.68, "top": [{"word": "the", "count": 4}, {"word": "dog", "count": 2}]}`,
and an empty file with `--json --longest --avg` prints
`{"words": 0, "longest": null, "avg": 0.0}`.
