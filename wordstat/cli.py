"""Command line: python3 -m wordstat [--json] [--top N] <file>."""
import argparse
import json
import sys

from wordstat import core

USAGE = "python3 -m wordstat [--json] [--top N] <file>"


def _positive_int(value):
    n = int(value)
    if n < 1:
        raise ValueError(value)
    return n


def _parser():
    p = argparse.ArgumentParser(
        prog="python3 -m wordstat", usage=USAGE, allow_abbrev=False)
    p.add_argument("--json", action="store_true")
    p.add_argument("--top", type=_positive_int, metavar="N")
    p.add_argument("file")
    return p


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        args = _parser().parse_args(argv)
    except SystemExit as e:
        return e.code
    try:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print("wordstat: %s" % e, file=sys.stderr)
        return 1
    if args.json:
        result = {"words": core.count(text)}
        if args.top is not None:
            result["top"] = [{"word": w, "count": n}
                             for w, n in core.top(text, args.top)]
        print(json.dumps(result))
    elif args.top is None:
        print("words: %d" % core.count(text))
    else:
        for word, n in core.top(text, args.top):
            print("%s: %d" % (word, n))
    return 0
