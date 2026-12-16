#!/usr/bin/env python3
"""The 2 AM Three-Ingredient Snack Recipe Contest (make.fun).

Writes ONE text (at most 600 characters, English, no trailing newline)
to /output/entry.txt (or $OUTPUT_DIR/entry.txt, else ./output/entry.txt).
Original candidates are scored on the published judge criteria:
on-subject specificity, the required elements, a concrete detail or
twist, and quotable length. Deterministic: fixed strings and fixed
arithmetic only, no randomness, no network, no clock.
"""
import os

CANDIDATES = ['2 A.M. Crispy Cheese-Egg Toast — 3 ingredients: 1 slice of bread, 1 egg, a handful of grated cheese.\n1. Scatter the cheese in a dry nonstick pan over medium heat; let it melt and lace at the edges, about 2 minutes.\n2. Crack the egg straight onto the cheese, break the yolk, and press the bread on top.\n3. Cook 1 minute, flip, and toast 30 seconds until the cheese is crisp and golden.\nEat it over the pan: crunchy, salty, runny in the middle, and only one pan to wash.', 'Cheese-egg toast: melt grated cheese in a dry pan, crack an egg on it, press bread on top, flip once, eat. Three ingredients, five minutes.', 'Midnight egg toast: fry an egg, melt cheese on bread under it, combine, eat standing at the counter.']

MARKERS = ['bread', 'egg', 'cheese', '2 minutes', 'flip', 'crisp', 'one pan']
CAP = 600


def score(line):
    low = line.lower()
    s = 0
    if 1 <= len(line) <= CAP and line.strip():
        s += 4
    s += 5 * sum(1 for m in MARKERS if m.lower() in low)
    if CAP > 200:
        s += min(12, len(line) // 55)
    elif 70 <= len(line) <= 170:
        s += 4
    elif len(line) <= CAP:
        s += 2
    if line.endswith((".", "!")):
        s += 1
    if ":" in line or "\n" in line:
        s += 2
    return s


def pick_best():
    return sorted(CANDIDATES, key=lambda c: (-score(c), len(c), c))[0]


def main():
    line = pick_best()
    assert 1 <= len(line) <= CAP, len(line)
    assert line.strip() and not line.endswith("\n")
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.path.join(
            os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        assert f.read() == data, "read-back mismatch"
    print(line)
    print(len(line), "chars,", len(line.split()), "words, score", score(line))


if __name__ == "__main__":
    main()
