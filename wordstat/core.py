"""Counting words."""
import re

WORD = re.compile(r"[A-Za-z0-9']+")


def words(text):
    """The words of text, lower-cased, in order."""
    return [w.lower() for w in WORD.findall(text)]


def count(text):
    """The number of words in text."""
    return len(words(text))


def unique(text):
    """The number of distinct words in text."""
    return len(set(words(text)))
