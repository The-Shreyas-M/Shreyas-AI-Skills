# Copied from engines/clip-video/clipper/tighten.py (each engine installs on its own).
"""Remove long pauses and filler words from a snapped source range."""
import re

FILLER = re.compile(r'^(um+|uh+|uhm+|erm+|hmm+|mm+)[.,!?]*$', re.I)


def segments(start, end, words, max_gap=0.6, keep_after=0.15, keep_before=0.10, min_cut=0.25, fillers=True):
    """Split [start, end] (source seconds) into the pieces to keep. `words` are dicts
    {'w','s','e'} inside that span, in time order. Returns (pieces, kept) where pieces is a
    list of (a, b) and kept is the words that survive (filler words removed)."""
    if fillers and words and all(FILLER.match(w['w'].strip()) for w in words):
        return [(start, end)], words
    cuts = []
    kept = list(words)
    if fillers:
        kept = []
        for i, w in enumerate(words):
            if FILLER.match(w['w'].strip()):
                # keep a sliver of the neighbours' tail and lead-in so they are never clipped
                a = min(w['s'], words[i - 1]['e'] + 0.06) if i > 0 else start
                b = max(w['e'], words[i + 1]['s'] - 0.06) if i + 1 < len(words) else end
                cuts.append((a, b))
            else:
                kept.append(w)
    for prev, nxt in zip(words, words[1:]):
        if nxt['s'] - prev['e'] > max_gap:
            cuts.append((prev['e'] + keep_after, nxt['s'] - keep_before))
    cuts = [(max(start, a), min(end, b)) for a, b in cuts]
    cuts.sort()
    merged = []
    for a, b in cuts:
        if b <= a:
            continue
        if merged and a <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    merged = [(a, b) for a, b in merged if b - a >= min_cut]
    pieces = []
    pos = start
    for a, b in merged:
        if a - pos >= 0.05:
            pieces.append((pos, a))
        pos = max(pos, b)
    if end - pos >= 0.05:
        pieces.append((pos, end))
    return pieces, kept


def slice_shots(shots, a, b):
    """`shots` are dicts with 'a','b' (seconds relative to the range start) plus other keys.
    Return the shots overlapping [a, b], clipped to it and re-based so that a == 0."""
    out = []
    for sh in shots:
        s, e = max(a, sh['a']), min(b, sh['b'])
        if e - s >= 0.04:
            out.append({**sh, 'a': s - a, 'b': e - a})
    if not out:
        mid = (a + b) / 2
        if shots:
            near = min(shots, key=lambda sh: abs((sh['a'] + sh['b']) / 2 - mid))
            out = [{**near, 'a': 0, 'b': b - a}]
        else:
            out = [{'a': 0, 'b': b - a}]
    return out
