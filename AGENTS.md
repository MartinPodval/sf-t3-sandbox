# sf-t3-sandbox

A synthetic sandbox product for testing the software factory's runtime. Its process facts are in
[`factory.md`](factory.md).

- `wordstat` is a small Python 3 CLI (standard library only) that prints word statistics of a
  text file. Tests live in `tests/`, one `test_*.py` per module, run by `./gate`.
- Behaviour is specified in `specs/`: one file per capability. A spec change proposed in a queue
  PR lives under `specs/changes/<name>.md`; the PR that builds it merges the change into the
  capability's file in `specs/` and deletes the change file (that is "archiving" it).
- Synthetic text only, in `examples/` and tests.
