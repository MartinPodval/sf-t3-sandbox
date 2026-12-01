"""Command line: python3 -m wordstat [--shortest] <file>."""
import sys

from wordstat import core

USAGE = "usage: python3 -m wordstat [--shortest] <file>"


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    options = [a for a in argv if len(a) > 1 and a.startswith("-")]
    files = [a for a in argv if a not in options]
    if len(files) != 1 or any(o != "--shortest" for o in options):
        print(USAGE, file=sys.stderr)
        return 2
    try:
        with open(files[0], encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print("wordstat: %s" % e, file=sys.stderr)
        return 1
    print("words: %d" % core.count(text))
    if options:
        print("shortest: %s (%d)" % (core.shortest(text) or ("-", 0)))
    return 0
