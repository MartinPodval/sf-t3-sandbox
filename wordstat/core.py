"""Counting words."""
import re
from collections import Counter
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction

LINE_BREAK = re.compile(r"\r\n|\n|\r")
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


def lines(text):
    """The number of lines in text: line breaks (\\n, \\r\\n, \\r), plus one for an unterminated last line."""
    n = len(LINE_BREAK.findall(text))
    if text and text[-1] not in "\r\n":
        n += 1
    return n


def chars(text):
    """The number of Unicode code points in text, line breaks included."""
    return len(text)


def longest(text):
    """The longest word of text as (word, length), the first of equals; None when there are no words."""
    found = words(text)
    if not found:
        return None
    word = max(found, key=len)  # max keeps the first of several equal keys
    return word, len(word)


def avg(text):
    """The mean word length of text, rounded half up to two decimals, as a Decimal; 0.00 with no words."""
    found = words(text)
    if not found:
        return Decimal("0.00")
    exact = Fraction(sum(len(w) for w in found), len(found))
    return (Decimal(exact.numerator) / Decimal(exact.denominator)).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP)
