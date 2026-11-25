"""Command line: python3 -m wordstat [--json] [--top N] <file>."""
import argparse
import json
import sys

from wordstat import core

USAGE = "usage: python3 -m wordstat [--json] [--top N] <file>"


def positive_int(value):
    n = int(value)
    if n < 1:
        raise ValueError(value)
    return n


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError(message)


def parse(argv):
    parser = Parser(prog="python3 -m wordstat", usage=USAGE[len("usage: "):],
                    allow_abbrev=False, add_help=False)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--top", type=positive_int)
    parser.add_argument("file")
    return parser.parse_args(argv)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        args = parse(argv)
    except ValueError:
        print(USAGE, file=sys.stderr)
        return 2
    try:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print("wordstat: %s" % e, file=sys.stderr)
        return 1
    if args.json:
        result = {"words": core.count(text)}
        if args.top is not None:
            result["top"] = [{"word": w, "count": n} for w, n in core.top(text, args.top)]
        print(json.dumps(result))
    elif args.top is None:
        print("words: %d" % core.count(text))
    else:
        for word, n in core.top(text, args.top):
            print("%s: %d" % (word, n))
    return 0
