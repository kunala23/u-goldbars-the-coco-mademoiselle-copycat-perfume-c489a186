import os

RECIPE = """Citrus Rose Veil - an original inspired-by blend (not affiliated)

For one 10 ml dark spray: 8 ml perfumer's alcohol (or 190-proof vodka), funnel, cosmetic-grade oils.

1. Base first: patchouli 3 drops, vetiver 2, vanilla 4, white musk fragrance oil 6. Swirl 10 seconds; the warm skin-like floor.
2. Heart: May rose 8 drops, jasmine 6, lychee fragrance oil 4. Swirl. My twist: lychee keeps the rose juicy, not powdery.
3. Top last: add Sicilian orange (sweet orange) 10 drops and bergamot 12. Cap and shake 20 seconds.
4. Rest 48 hours in a dark cupboard, shaking once a day. No long maceration needed.
5. Test on paper, then a small skin patch test. Spray once on each wrist; do not rub.

Citrus opens, rose-jasmine-lychee blooms, patchouli-vetiver-vanilla-musk lingers cleanly. Keep from flame.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
