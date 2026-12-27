"""Visual-order Hebrew for Pillow builds without libraqm.

Reverses the string and puts runs of Latin letters, digits and their
punctuation back in reading order. Enough for short labels; brackets are
not mirrored, so keep them out of the labels.
"""
import re

LTR = re.compile(r"[A-Za-z0-9][A-Za-z0-9%=.:,/·&+\- ]*[A-Za-z0-9%]|[A-Za-z0-9]")


def visual(text):
    out, last = [], 0
    for m in LTR.finditer(text):
        out.append(text[last:m.start()][::-1])
        out.append(m.group())
        last = m.end()
    out.append(text[last:][::-1])
    return "".join(reversed(out))
