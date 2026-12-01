"""Command line: python3 -m wordstat [--json] [--shortest] <file>."""
import json
import sys

from wordstat import core

USAGE = "usage: python3 -m wordstat [--json] [--shortest] <file>"
OPTIONS = {"--json", "--shortest"}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    options = [a for a in argv if len(a) > 1 and a.startswith("-")]
    files = [a for a in argv if a not in options]
    if len(files) != 1 or not OPTIONS.issuperset(options):
        print(USAGE, file=sys.stderr)
        return 2
    try:
        with open(files[0], encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print("wordstat: %s" % e, file=sys.stderr)
        return 1
    count = core.count(text)
    want_shortest = "--shortest" in options
    found = core.shortest(text) if want_shortest else None
    if "--json" in options:
        stats = {"words": count}
        if want_shortest:
            stats["shortest"] = found and {"word": found[0], "length": found[1]}
        print(json.dumps(stats))
    else:
        print("words: %d" % count)
        if want_shortest:
            print("shortest: %s (%d)" % (found or ("-", 0)))
    return 0
