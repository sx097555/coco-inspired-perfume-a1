"""Parisian Lychee Spritz: an original Coco Mademoiselle-inspired DIY perfume.

Writes the recipe (<=800 chars) to /output/entry.txt.
"""
import os

RECIPE = """Parisian Lychee Spritz (30 ml, Coco-inspired, not a copy)
Need: 30 ml spray bottle, funnel, perfumer's alcohol (or plain vodka), distilled water, oils below, a strip of orange peel.
1. Pour 24 ml alcohol in. Add base first: 4 drops patchouli, 3 vetiver, 6 vanilla, 8 white musk. Swirl 10 seconds.
2. Heart: 10 drops May rose (or rose), 8 jasmine, 6 lychee fragrance oil. Swirl.
3. Sparkling top: 18 drops bergamot, 12 sweet/Sicilian orange. Steep the peel 10 minutes, then remove it — a spritz garnish that lifts the citrus.
4. Add 2 ml distilled water, cap, shake 30 seconds.
5. Rest dark 24-48 hours, shaking daily. Spray pulse points; patch-test first.
Orange-bergamot first, rosy lychee-jasmine next, soft musky vanilla last.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
