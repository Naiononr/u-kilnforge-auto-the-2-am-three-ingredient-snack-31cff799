#!/usr/bin/env python3
"""Pick the best 2 A.M. three-ingredient snack recipe.

At 2 A.M. the recipe must be honest about constraints: three
ingredients you already own, one pan, a few minutes, and a payoff
that feels like cheating. Candidates are scored on naming their
ingredients, giving timed steps, and promising minimal washing up,
all inside a 600-character cap.
"""

import os
from pathlib import Path

CAP = 600

CANDIDATES = [
    "2 A.M. Crispy Cheese-Egg Toast — 3 ingredients: 1 slice of bread, 1 egg, a handful of grated cheese.\n1. Scatter the cheese in a dry nonstick pan over medium heat; let it melt and lace at the edges, about 2 minutes.\n2. Crack the egg straight onto the cheese, break the yolk, and press the bread on top.\n3. Cook 1 minute, flip, and toast 30 seconds until the cheese is crisp and golden.\nEat it over the pan: crunchy, salty, runny in the middle, and only one pan to wash.",
    "2 A.M. Peanut Butter Banana Melt — 3 ingredients: bread, peanut butter, half a banana.\n1. Spread, slice, sandwich.\n2. Toast in a dry pan 2 minutes a side until the banana goes jammy.\nEat warm; one pan, zero regrets.",
    "2 A.M. Garlic Butter Noodles — 3 ingredients: instant noodles, butter, garlic powder.\n1. Boil noodles 3 minutes, drain, keep a splash of water.\n2. Melt butter in the same pot, add garlic and noodles, toss.\nSlurp straight from the pot.",
    "2 A.M. Cinnamon Sugar Tortilla — 3 ingredients: tortilla, butter, cinnamon sugar.\n1. Butter the tortilla, shower with cinnamon sugar.\n2. Crisp in a pan 1 minute a side, roll it up.\nTastes like a churro that gave up early, in a good way.",
]

MARKERS = ("3 ingredients", "2 A.M.", "pan", "minutes", "wash", "crisp")


def score(text: str) -> tuple:
    """Over-cap recipes lose; timed steps and one-pan cleanup win.

    Quantities matter at 2 A.M. — "1 egg" beats "some eggs" when
    you are half asleep — so digits in the ingredient line count
    toward the score too.
    """
    if len(text) > CAP:
        return (-1, 0, 0, 0)
    hits = sum(1 for marker in MARKERS if marker in text)
    steps = sum(1 for line in text.splitlines() if line[:2] in ("1.", "2.", "3."))
    quantities = sum(1 for ch in text.splitlines()[0] if ch.isdigit())
    return (hits, steps, quantities, len(text))


def pick_best(texts):
    return max(texts, key=score)


def output_path() -> Path:
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return Path(env) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("output/entry.txt")


def main() -> None:
    winner = pick_best(CANDIDATES)
    assert len(winner) <= CAP, f"winner is {len(winner)} chars, cap is {CAP}"
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(winner, encoding="utf-8")
    read_back = target.read_text(encoding="utf-8")
    assert read_back == winner, "read-back does not match the winning recipe"
    assert not read_back.endswith("\n"), "entry must not end with a newline"
    print(f"wrote {len(winner)} chars to {target}")
    print(winner)


if __name__ == "__main__":
    main()
