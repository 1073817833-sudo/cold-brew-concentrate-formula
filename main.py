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


def main():
    if not 1 <= len(RECIPE) <= 180:
        raise ValueError("recipe must be 1-180 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    os.chmod(target, 0o644)
    print(RECIPE)
    print("wrote", target, f"({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
