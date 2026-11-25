"""Counting words."""
import re
from collections import Counter

WORD = re.compile(r"[A-Za-z0-9']+")


def words(text):
    """The words of text, lower-cased, in order."""
    return [w.lower() for w in WORD.findall(text)]


def count(text):
    """The number of words in text."""
    return len(words(text))


def top(text, n):
    """The n most frequent words of text as (word, count): higher count first, then alphabetical."""
    counts = Counter(words(text))
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]
