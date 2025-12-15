# justifier_hunspell.py
# Greedy + DP text justification with optional hyphenation using Hunspell.
# Usage: python justifier_hunspell.py

import hunspell
import time
import tracemalloc
from typing import List

# ---------------- Hyphenation helper (Hunspell) ----------------
# Англи үгийн толь ашиглах (замыг өөрийн системийн dictionary-д тохируулна)
try:
    hobj = hunspell.HunSpell('/usr/share/hunspell/en_US.dic', '/usr/share/hunspell/en_US.aff')
except Exception as e:
    print("Hunspell dictionary load failed:", e)
    hobj = None

def hyphenate_word_hunspell(word: str, hobj: hunspell.HunSpell) -> List[str]:
    """Return list of pieces where all but last piece get '-' appended."""
    if hobj is None:
        return [word]
    points = hobj.hyphenate(word)
    if not points:
        return [word]
    pieces = []
    prev = 0
    for p in points:
        pieces.append(word[prev:p] + '-')
        prev = p
    pieces.append(word[prev:])
    return pieces

# ---------------- Core helpers ----------------
def distribute_spaces(words: List[str], M: int) -> str:
    if len(words) == 0:
        return ' ' * M
    if len(words) == 1:
        w = words[0]
        return w + ' ' * max(0, M - len(w))
    total_chars = sum(len(w) for w in words)
    slots = len(words) - 1
    spaces_needed = max(0, M - total_chars)
    base = spaces_needed // slots
    extra = spaces_needed % slots
    parts = []
    for i, w in enumerate(words[:-1]):
        parts.append(w)
        parts.append(' ' * (base + (1 if i < extra else 0)))
    parts.append(words[-1])
    return ''.join(parts)

# ---------------- Greedy with Hunspell hyphenation ----------------
def justify_greedy_hunspell(words: List[str], M: int, hobj=None) -> List[str]:
    i = 0
    n = len(words)
    lines = []
    while i < n:
        j = i
        length = len(words[j])
        if length > M:
            pieces = hyphenate_word_hunspell(words[j], hobj) if hobj else [words[j]]
            if len(pieces) == 1:
                lines.append(words[j])
                i += 1
                continue
            else:
                first = pieces[0]
                rest = pieces[1:]
                words = words[:j] + [first] + rest + words[j+1:]
                n = len(words)
                length = len(words[j])
        while j+1 < n and length + 1 + len(words[j+1]) <= M:
            j += 1
            length += 1 + len(words[j])
        line_words = words[i:j+1]
        if j == n-1:
            line = ' '.join(line_words)
            pad = M - len(line)
            if pad > 0:
                line = line + ' ' * pad
        else:
            line = distribute_spaces(line_words, M)
        lines.append(line)
        i = j + 1
    return lines

# ---------------- DP with Hunspell hyphenation ----------------
def justify_dp_hunspell(orig_words: List[str], M: int, hobj=None) -> List[str]:
    tokens = []
    for w in orig_words:
        if hobj and len(w) > M:
            pieces = hyphenate_word_hunspell(w, hobj)
            if len(pieces) == 1:
                tokens.append(w)
            else:
                tokens.extend(pieces)
        else:
            tokens.append(w)
    n = len(tokens)
    INF = 10**18
    dp = [INF] * (n + 1)
    choice = [-1] * (n + 1)
    dp[n] = 0
    for i in range(n-1, -1, -1):
        length = 0
        for j in range(i, n):
            if j == i:
                length = len(tokens[j])
            else:
                length += 1 + len(tokens[j])
            if length > M: break
            cost = 0 if j == n-1 else (M - length) ** 2
            if cost + dp[j+1] < dp[i]:
                dp[i] = cost + dp[j+1]
                choice[i] = j+1
    lines = []
    i = 0
    while i < n:
        j = choice[i]
        if j == -1:
            lines.append(tokens[i])
            i += 1
            continue
        lw = tokens[i:j]
        if j == n:
            line = ' '.join(lw)
            pad = M - len(line)
            if pad > 0:
                line = line + ' ' * pad
        else:
            line = distribute_spaces(lw, M)
        lines.append(line)
        i = j
    return lines

# ---------------- Measurement helper ----------------
def measure(func, *args, repeat=3):
    times = []
    outs = None
    mems = []
    for _ in range(repeat):
        tracemalloc.start()
        t0 = time.perf_counter()
        out = func(*args)
        t1 = time.perf_counter()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        times.append(t1 - t0)
        mems.append(peak)
        outs = out
    return outs, min(times), max(mems)

# ---------------- Demo main ----------------
if __name__ == '__main__':
    M = 16
    text = "This is an example of text justification".split()
    print("Input:", text, "M=", M)

    outg, tg, mg = measure(justify_greedy_hunspell, text.copy(), M, hobj)
    print(f"\nGreedy+Hunspell (time {tg:.6f}s, peak mem {mg} bytes):")
    for l in outg:
        print("|" + l + "|")

    outd, td, md = measure(justify_dp_hunspell, text, M, hobj)
    print(f"\nDP+Hunspell (time {td:.6f}s, peak mem {md} bytes):")
    for l in outd:
        print("|" + l + "|")
