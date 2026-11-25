"""Counting words."""
import re

WORD = re.compile(r"[A-Za-z0-9']+")


def words(text):
    """The words of text, lower-cased, in order."""
    return [w.lower() for w in WORD.findall(text)]


def count(text):
    """The number of words in text."""
    return len(words(text))


def top(text, n):
    """The n most frequent words as (word, count): count descending, then word."""
    counts = {}
    for w in words(text):
        counts[w] = counts.get(w, 0) + 1
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:n]
