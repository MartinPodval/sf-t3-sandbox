"""Counting words."""
import re

WORD = re.compile(r"[A-Za-z0-9']+")


def words(text):
    """The words of text, lower-cased, in order."""
    return [w.lower() for w in WORD.findall(text)]


def count(text):
    """The number of words in text."""
    return len(words(text))


def shortest(text):
    """(word, length) of the first of the shortest words of text, or None if it has none."""
    word = min(words(text), key=len, default=None)
    return None if word is None else (word, len(word))
