#!/usr/bin/env python3
"""Write one short iced matcha latte recipe, measured in grams."""

import os
from pathlib import Path

RECIPE = """Perfect Iced Matcha Latte (1 glass)

Ingredients
- 3 g ceremonial matcha
- 45 g water at 75 C (167 F)
- 10 g honey
- 150 g cold whole milk (or oat milk)
- 90 g ice

Steps
1. Sift the matcha into a small bowl so no lumps survive.
2. Add the water and whisk fast in a W zigzag for 15-20 seconds,
   until glossy with a fine foam. Whisk in the honey while warm.
3. Fill a glass with the ice, pour in the cold milk, then pour the
   matcha slowly over the ice (or over the back of a spoon) so it
   floats in a green layer. Stir once before drinking.

Tip: never use boiling water. At 75 C the matcha stays sweet and
vivid; above 80 C it turns bitter and dull. Keep the ratio at
1 g matcha per 50 g milk, so the flavour still stands up to the
melting ice.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
