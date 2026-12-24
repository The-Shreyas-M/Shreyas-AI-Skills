"""Tighten a Short's ranges (cut long pauses and fillers) and mark words worth highlighting."""
import re

import tighten

NUMBER = re.compile(r'^[$₹€£]?\d[\d,.]*(%|k|m|bn|x|\+)?$', re.I)


def bare(text):
    return re.sub(r"[.,;:?!\"']", "", text).lower()


def is_key(text, emphasis=()):
    """True for a number / money / percent, or a word the config lists under "emphasis"."""
    w = text.strip().strip(".,;:?!\"'")
    return bool(NUMBER.match(w)) or bare(w) in {bare(e) for e in emphasis}


def pieces(rs, words, keep=False, fps=30):
    """rs: [(a, b)] source ranges; words: [(s, e, text)].
    Returns [(a, b, words_in_piece)], edges on frame boundaries so audio and video stay in step."""
    snap = lambda t: round(t * fps) / fps
    out = []
    for a, b in rs:
        inside = [{'w': t, 's': s, 'e': e} for s, e, t in words if s >= a - 0.05 and e <= b + 0.2]
        cut, kept = ([(a, b)], inside) if keep or not inside else tighten.segments(a, b, inside)
        cut = [(snap(x), snap(y)) for x, y in cut]
        got = [[] for _ in cut]
        for w in kept:
            mid = (w['s'] + w['e']) / 2
            gap = lambda i: max(cut[i][0] - mid, mid - cut[i][1], 0)
            got[min(range(len(cut)), key=gap)].append((w['s'], w['e'], w['w']))
        out += [(x, y, g) for (x, y), g in zip(cut, got)]
    return out
