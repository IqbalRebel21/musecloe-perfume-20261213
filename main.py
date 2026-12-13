"""Write one short DIY perfume recipe inspired by Coco Mademoiselle's public notes."""

import os

RECIPE = (
    "Sunlit Lychee Rose (10ml spray, ~16% perfume oil)\n"
    "Need: 10ml spray bottle, dropper, 8.4ml perfumer's alcohol (or "
    "190-proof grain alcohol), oils below.\n"
    "My twist: build upside-down - clean patchouli first, citrus last - "
    "with lychee gluing fruit to flowers.\n"
    "1. Base, into the bottle: white musk 3 drops, vanilla 2, patchouli 3, "
    "vetiver 1. Swirl; musk+vanilla soften the patchouli.\n"
    "2. Heart: May rose 5 drops, jasmine 4, lychee 4.\n"
    "3. Top: sweet (Sicilian-style) orange 6 drops, bergamot FCF 4.\n"
    "4. Add alcohol, cap, shake 30 seconds. Rest dark 48 hours, shaking "
    "daily - no long maceration. Spray pulse points.\n"
    "Safety: patch-test inner forearm, wait 24h; never wear oils undiluted; "
    "alcohol is flammable; FCF bergamot avoids sun sensitivity. Label, "
    "store cool/dark, stop if it itches."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(RECIPE)


if __name__ == "__main__":
    main()
