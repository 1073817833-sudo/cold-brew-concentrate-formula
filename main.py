"""Cold brew concentrate formula entry.

The recipe is a fixed-ratio concentrate: 100g of coarse, sea-salt-grind
coffee to 800g of room-temperature water (1:8), steeped covered for
16 hours, strained twice, then diluted 1:2 with water to serve.
The one secret that keeps it sweet instead of bitter is never squeezing
the grounds while straining.

Running this program writes the recipe to entry.txt under /output
(or $MAKEFUN_OUTPUT_DIR) and prints it.
"""

import os

RECIPE = (
    "Mix 100g coarse coffee (sea-salt grind) + 800g room-temp water; "
    "steep covered 16h, strain twice, dilute 1:2 with water. "
    "Secret: never squeeze the grounds—bitterness stays behind."
)


def check_recipe(recipe):
    """Enforce the competition's 180-character cap before writing."""
    if not 1 <= len(recipe) <= 180:
        raise ValueError("recipe must be 1-180 characters")
    if not recipe.strip():
        raise ValueError("recipe must not be only whitespace")
    return recipe


def main():
    recipe = check_recipe(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(recipe)
    os.chmod(target, 0o644)
    print(recipe)
    print("wrote", target, f"({len(recipe)} characters)")


if __name__ == "__main__":
    main()
