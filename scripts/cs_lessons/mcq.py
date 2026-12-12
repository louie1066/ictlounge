"""Multiple choice helpers for CS lesson activities. Every activity question follows the IGCSE ICT unit test
rules: four answers (one correct, three wrong) or True / False. build_activities.py places the correct answer
(A to D spread evenly, never three times in a row; True is always A) and js/activity.js shuffles on each load.

Item format in a data file:
    choice(ask, correct, wrong, explain, code=None)   four answers: wrong is a list of three
    tf(ask, value, explain, code=None)                True or False statement; value is True or False
The wrong-answer helpers below give three believable mistakes for a number conversion."""


def choice(ask, correct, wrong, explain, code=None):
    wrong = [str(w) for w in wrong]
    correct = str(correct)
    assert len(wrong) == 3, f"need three wrong answers: {ask}"
    assert correct not in wrong and len(set(wrong)) == 3, f"repeated answer: {ask} {correct} {wrong}"
    item = {"ask": ask, "correct": correct, "wrong": wrong, "explain": explain}
    if code:
        item["code"] = code
    return item


def tf(ask, value, explain, code=None):
    item = {"ask": ask, "tf": bool(value), "explain": explain}
    if code:
        item["code"] = code
    return item


def spaced(bits):
    """Binary in groups of four for easy reading."""
    return " ".join(bits[i:i + 4] for i in range(0, len(bits), 4))


def pick3(correct, candidates, fallback):
    """The first three different candidates that are not the correct answer; fallback() tops the list up."""
    out = []
    for c in list(candidates) + list(fallback):
        if c is None or c == correct or c in out:
            continue
        out.append(c)
        if len(out) == 3:
            return out
    raise ValueError(f"not enough wrong answers for {correct}")


def denary_wrong(bits):
    """Mistakes when changing binary into denary: reading the bits backwards, missing a 1,
    adding a column that holds 0, and starting the place values at 2 instead of 1."""
    n, size = int(bits, 2), len(bits)
    ones = [2 ** (size - 1 - i) for i, b in enumerate(bits) if b == "1"]
    zeros = [2 ** (size - 1 - i) for i, b in enumerate(bits) if b == "0"]
    cands = [int(bits[::-1], 2), n - min(ones), n + min(zeros) if zeros else None, n * 2,
             n - max(ones), n + max(zeros) if zeros else None]
    return [str(c) for c in pick3(n, [c for c in cands if c is not None and c > 0], range(n + 1, n + 20))]


def binary_wrong(n, size):
    """Mistakes when changing denary into binary: bits written backwards (remainders read top to bottom),
    a 1 in the wrong column, a missed 1 and an extra 1. All answers have the same number of bits."""
    mask = 2 ** size - 1
    low = n & -n
    zero_cols = [2 ** k for k in range(size) if not n & 2 ** k]
    cands = [int(format(n, f"0{size}b")[::-1], 2), n ^ low ^ (low << 1) if low << 1 <= mask else None,
             n - low if n - low else None, n + zero_cols[0] if zero_cols else None,
             n - (1 << (n.bit_length() - 1)) + (1 << (n.bit_length() - 2)) if n.bit_length() > 1 else None]
    picked = pick3(n, [c for c in cands if c is not None and 0 < c <= mask], [n ^ (1 << k) for k in range(size)])
    return [spaced(format(c, f"0{size}b")) for c in picked]


def hex_digits_wrong(h):
    """Mistakes in a hex answer: digits in the wrong order, and one digit one too big or too small."""
    def bump(s, i, d):
        v = int(s[i], 16) + d
        return s[:i] + format(v, "X") + s[i + 1:] if 0 <= v <= 15 else None
    cands = [h[::-1], bump(h, len(h) - 1, 1), bump(h, 0, -1), bump(h, 0, 1), bump(h, len(h) - 1, -1)]
    if len(h) > 1:
        cands.insert(1, h[1] + h[0] + h[2:])
    return pick3(h, cands, [format((int(h, 16) + k) % 16 ** len(h), f"0{len(h)}X") for k in range(2, 40)])


def hex_denary_wrong(h):
    """Mistakes when changing hex into denary: digits read backwards, columns treated as 10s, and a letter
    value one out (for example A taken as 11)."""
    n = int(h, 16)
    as_tens = sum(int(d, 16) * 10 ** (len(h) - 1 - i) for i, d in enumerate(h))
    letters = [i for i, d in enumerate(h) if d in "ABCDEF"]
    off = n + 16 ** (len(h) - 1 - letters[0]) if letters else n + 16
    cands = [int(h[::-1], 16), as_tens, off, n - 16, n + 1]
    return [str(c) for c in pick3(n, [c for c in cands if c > 0], range(n + 2, n + 40))]
