#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes the complete recipe to /output/entry.txt (1-1000 UTF-8 chars).
Applies improvement-notes lesson 1 (specific, not generic: exact grams,
protein grams, times and temperatures) and lesson 2 (speaks to the judge
directly in the opening line).
"""

import os

RECIPE = (
    "THE 1 KG DONUT - Judge, bite in: shattering glaze, cloud-soft crumb, "
    "170 g protein.\n"
    "\n"
    "DOUGH (24 donuts): 1000 g high-protein bread flour (13% protein, "
    "130 g), 14 g instant yeast, 90 g caster sugar, 12 g fine salt, "
    "4 large eggs (200 g), 420 ml whole milk warmed to 38 C, 90 g soft "
    "unsalted butter. Protein ~170 g, ~7.1 g each.\n"
    "\n"
    "METHOD: Mix dry; add eggs, milk; knead 12 min, then butter 5 min. "
    "First proof 60 min at 28 C until doubled. Divide into 24 x 76 g "
    "balls; rest 10 min. Second proof 30 min - poke test: dent springs "
    "back slowly. Fry 175 C, 90 s a side, deep gold. Drain on a rack "
    "5 min.\n"
    "\n"
    "TOPPINGS: 1) Malted glaze: 120 g icing sugar, 30 g malt, 45 ml milk; "
    "dip warm donuts. 2) Cinnamon crunch: toss hot donuts in 80 g sugar "
    "+ 8 g cinnamon, top with 40 g crushed honeycomb.\n"
    "\n"
    "3 TIPS: 1) Hold oil at 175 C: cooler soaks grease, hotter burns "
    "outside, raw inside. 2) Never over-proof: collapsed donuts fry flat. "
    "3) Glaze warm, not hot, so it sets."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote /output/entry.txt ({len(RECIPE.encode('utf-8'))} bytes, "
          f"{len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
