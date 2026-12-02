#!/usr/bin/env python3
"""Nasi Goreng Terasi Bakar — make.fun entry program.

Writes one complete fried rice recipe (variant A, judge-tested best of
three drafts) as UTF-8 text to /output/entry.txt. Standard library only.

The recipe: day-old jasmine rice fried in a screaming-hot wok with
toasted shrimp paste (terasi bakar) and kecap manis caramelised at the
wok's edge, chicken, egg ribbons, carrot and green beans. Serves two.
"""

import os

HEADER = "NASI GORENG TERASI BAKAR (serves 2)"

INGREDIENTS = (
    "Rice: 400g day-old jasmine rice, fridge-cold, grains loosened.",
    "Sauce: 1 tbsp kecap manis, 1 tbsp light soy, 1 tsp dark soy, "
    "1 tsp fish sauce, 1/2 tsp sugar.",
    "Protein: 150g chicken thigh, 1cm dice; 2 eggs.",
    "Veg: 60g carrot, 60g green beans; 3 spring onions.",
    "Aromatics: 4 garlic, 2 shallots, 1 red chilli, "
    "1 tsp shrimp paste (terasi bakar).",
)

STEPS = (
    "1. Mix sauce. Heat wok on max 2 min till smoking; "
    "add 2 tbsp oil, swirl 10 sec.",
    "2. Fry chicken 3 min till browned; push aside. "
    "Scramble eggs 30 sec into ribbons.",
    "3. Garlic, shallots, chilli, terasi: fry 30 sec till fragrant.",
    "4. Add rice, press flat, leave 1 min for char, toss 2 min.",
    "5. Sauce round wok edge, toss 1 min; add veg, toss 1 min. "
    "Off heat, fold in spring onions.",
)

VARIATIONS = (
    "Variations: prawns + 1 tsp sambal instead of chicken; "
    "or mash 50g salted egg yolk in at step 5."
)

TIPS = (
    "Tips: (1) day-old rice, fridge-cold, never fresh; "
    "(2) wok smoking hot before oil; "
    "(3) sauce round the edge, never on rice - "
    "grains stay separate, smoky."
)

RECIPE = "\n".join(
    [HEADER, *INGREDIENTS, *STEPS, VARIATIONS, TIPS]
)

MAX_CHARS = 1000

# Every part the brief demands: sauce, protein, vegetables, egg and
# aromatics in the ingredient list, five numbered cooking steps, two
# variation ideas and three numbered tips. Checked before writing so
# a truncated recipe can never reach the gate.
REQUIRED_PARTS = (
    "Sauce:",
    "Protein:",
    "Veg:",
    "Aromatics:",
    "eggs",
    "1.",
    "2.",
    "3.",
    "4.",
    "5.",
    "Variations:",
    "Tips: (1)",
    "(2)",
    "(3)",
)


def main() -> None:
    text = RECIPE
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"recipe must be 1-{MAX_CHARS} chars, got {len(text)}"
        )
    missing = [part for part in REQUIRED_PARTS if part not in text]
    if missing:
        raise SystemExit(f"recipe is missing required parts: {missing}")
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
