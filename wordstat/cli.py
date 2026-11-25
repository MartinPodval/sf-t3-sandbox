"""Command line: python3 -m wordstat [--json] [--top N] [--lines] [--chars] [--longest] [--avg] <file>."""
import argparse
import json
import sys

from wordstat import core

USAGE = "usage: python3 -m wordstat [--json] [--top N] [--lines] [--chars] [--longest] [--avg] <file>"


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
    parser.add_argument("--lines", action="store_true")
    parser.add_argument("--chars", action="store_true")
    parser.add_argument("--longest", action="store_true")
    parser.add_argument("--avg", action="store_true")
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
        with open(args.file, encoding="utf-8", newline="") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError) as e:
        print("wordstat: %s" % e, file=sys.stderr)
        return 1
    if args.json:
        result = {"words": core.count(text)}
        if args.lines:
            result["lines"] = core.lines(text)
        if args.chars:
            result["chars"] = core.chars(text)
        if args.longest:
            found = core.longest(text)
            result["longest"] = None if found is None else {"word": found[0], "length": found[1]}
        if args.avg:
            result["avg"] = float(core.avg(text))
        if args.top is not None:
            result["top"] = [{"word": w, "count": n} for w, n in core.top(text, args.top)]
        print(json.dumps(result))
    else:
        if args.lines:
            print("lines: %d" % core.lines(text))
        if args.chars:
            print("chars: %d" % core.chars(text))
        if args.longest:
            found = core.longest(text)
            print("longest: (none)" if found is None else "longest: %s (%d)" % found)
        if args.avg:
            print("avg: %s" % core.avg(text))
        if args.top is None and not (args.lines or args.chars or args.longest or args.avg):
            print("words: %d" % core.count(text))
        elif args.top is not None:
            for word, n in core.top(text, args.top):
                print("%s: %d" % (word, n))
    return 0
