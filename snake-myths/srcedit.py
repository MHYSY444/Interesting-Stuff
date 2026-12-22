"""Whitespace-flexible source editing.

The page bodies are triple-quoted strings wrapped at column 95, and the
standfirsts are adjacent string literals concatenated implicitly.  Matching
them against their runtime value therefore fails silently, which has bitten
this build four times.  rep() matches on normalised whitespace instead.
"""
import re

def _rx(s):
    # words may be separated by line wrapping AND by the quote characters of
    # implicitly concatenated string literals, so allow both between words.
    return re.compile(r'[\s"]+'.join(re.escape(w) for w in s.split()))

def rep(src, old, new, *, count=1, label=""):
    """Replace `old` (matched ignoring line wrapping) with `new`. Raises on
    anything other than exactly `count` matches, so a miss is never silent."""
    rx = _rx(old)
    hits = list(rx.finditer(src))
    if len(hits) != count:
        raise LookupError(f"{label or old[:48]!r}: {len(hits)} matches, wanted {count}")
    for h in reversed(hits):
        src = src[:h.start()] + new + src[h.end():]
    return src
