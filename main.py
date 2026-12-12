"""The 3-Ingredient Home Recipe That Tastes Expensive entry for make.fun."""

import os

# The entry line: 129 characters, limit 160.
# Verified locally: entry.txt matches LINE exactly, no trailing newline.
# Written by this program to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline.
LINE = "Butter, garlic, stale sourdough: fry torn bread in garlic butter till golden, shower with flaky salt — a £30 starter for pennies."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
