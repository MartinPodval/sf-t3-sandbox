"""Command line: python3 -m wordstat [--unique] <file>."""
import sys

from wordstat import core


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    flags = [a for a in argv if a.startswith("-") and a != "-"]
    files = [a for a in argv if a not in flags]
    if len(files) != 1 or any(f != "--unique" for f in flags):
        print("usage: python3 -m wordstat [--unique] <file>", file=sys.stderr)
        return 2
    try:
        with open(files[0], encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print("wordstat: %s" % e, file=sys.stderr)
        return 1
    print("words: %d" % core.count(text))
    if "--unique" in flags:
        print("unique: %d" % core.unique(text))
    return 0
