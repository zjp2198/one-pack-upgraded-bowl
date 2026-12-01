#!/usr/bin/env python3
"""Midnight Carbonara entry for make.fun's "One Pack, One Seriously
Upgraded Bowl" bounty.

Writes one complete upgraded instant-noodle recipe (979 characters) to
/output/entry.txt, where the judge reads it. Pure stdlib, deterministic,
no randomness, no network, no clock, no input data. The same text is
written on every run.

The recipe: one 85g pack of chicken instant noodles rebuilt as a
carbonara — the seasoning sachet and starchy noodle water become a glossy
butter sauce, a whisked egg and yolk set it off the heat, crisp pancetta
and peas finish the bowl. No miso-butter: the field is flooded with it.
"""

import os
from pathlib import Path

# The recipe, in full. Frozen text: the sealed gate scores this exact
# string (1-1000 characters), so revise the code around it, never the words.
RECIPE = """Midnight Carbonara — One Pack, Seriously Upgraded

One 85g pack chicken noodles. Broth boost: 15g butter, 1 tsp soy, 1 tsp rice vinegar. Protein: 60g pancetta, diced. Veg: 60g peas, 2 spring onions. Egg: 1 egg + 1 yolk. Toppings: 20g parmesan, 1 tsp black pepper, 1 tsp chilli crisp, zest, 1/2 lemon.

1. Whisk egg, yolk, parmesan, pepper, zest.
2. Fry pancetta 4 min medium-high till crisp; add peas 1 min.
3. Boil 500ml water; cook noodles 2 min 30 sec; save 120ml water.
4. Off heat, toss noodles with butter, sachet, soy, vinegar and 60ml water. Wait 30 sec, stir in egg mix and 60ml water till glossy.
5. Top with pancetta, peas, onions, chilli crisp.

Variations: (a) Mushroom: 80g shiitake for pancetta, fried 5 min. (b) Smoky: 1/2 tsp smoked paprika in the egg mix, jalapeño for the crisp.

Tips: 1) Egg mix in off the heat, or it scrambles. 2) Undercook 30 sec; noodles finish in the sauce, springy not soggy. 3) Loosen with noodle water only; plain water thins flavour."""


def validate_recipe() -> None:
    """Fail loudly before writing, instead of handing the judge a file
    the sealed gate would list invalid (UTF-8, 1-1000 chars, not only
    whitespace), or a recipe missing a piece the brief requires."""
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars, gate is 1-1000"
    assert RECIPE.strip(), "recipe must not be only white space"
    RECIPE.encode("utf-8")  # raises if the text is not UTF-8
    for required in (
        "One 85g pack",          # built on one single pack, never doubled
        "Broth boost:", "Protein:", "Veg:", "Egg:", "Toppings:",
        "Variations:", "Tips:", "sachet",
    ):
        assert required in RECIPE, f"recipe is missing {required!r}"
    assert RECIPE.count("min") >= 3, "steps need times"


def main() -> None:
    validate_recipe()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = Path(out_dir) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts the file's characters (1-1000).
    out.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
