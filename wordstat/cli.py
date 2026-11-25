"""Command line: python3 -m wordstat <file>."""
import sys

from wordstat import core


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print("usage: python3 -m wordstat <file>", file=sys.stderr)
        return 2
    try:
        with open(argv[0], encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print("wordstat: %s" % e, file=sys.stderr)
        return 1
    print("words: %d" % core.count(text))
    return 0
