#!/usr/bin/env python3
"""Write one 10-minute, high-protein student breakfast recipe.

Entry for the make.fun bounty "Fridge Raid Breakfast: The $5 Student
Recipe Contest" (slug u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6).
Writes a single recipe of at most 1000 characters to /output/entry.txt.
Python 3 standard library only; deterministic; no network.
"""

import os

RECIPE = """Sunrise Eggs on Toast
2 eggs, 1 slice bread, 60 g frozen spinach, 100 g Greek yogurt, 1 tsp oil, salt, pepper, smoked paprika.
1. Toast the bread. Heat the oil in one pan over medium heat.
2. Add the spinach and a pinch of salt; stir 2 minutes until wilted and the water has cooked off, so the toast stays crisp.
3. Push the spinach aside, crack in the eggs and fry 2-3 minutes until the whites set and the yolks stay runny.
4. Pile the spinach and eggs on the toast. Spoon the yogurt beside the eggs, then a dusting of paprika and a grind of pepper.
About 28 g protein per serving."""

# The house gate: /output/entry.txt must be UTF-8 text of 1 to 1000
# characters, not only white space. Fail loudly here rather than
# shipping a bad entry.
MAX_CHARS = 1000


def main():
    text = RECIPE.strip()
    if not text or len(text) > MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
