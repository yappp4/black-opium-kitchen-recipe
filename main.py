# SPDX-License-Identifier: MIT
"""Kitchen perfumery: a beginner inspired-by Black Opium recipe.

Writes one short recipe text (at most 1000 characters) to entry.txt in the
output directory the grader provides. The recipe is an original kitchen
blend built around the publicly known Black Opium notes; it is not the
original formula.
"""

RECIPE = (
    "Inspired-by Black Opium, kitchen batch 30.0 g (not the original formula). "
    "Weigh on a 0.1 g kitchen scale into an amber bottle. "
    "Base: vanilla absolute 1.4 g, black coffee CO2 extract 1.2 g, "
    "patchouli oil 0.3 g, cedarwood oil 0.2 g. "
    "Heart: jasmine absolute 0.5 g, orange blossom (neroli) oil 0.4 g. "
    "Top: pear accord 0.4 g, pink pepper oil 0.1 g. "
    "Scent total 4.5 g; add 25.5 g perfumer's alcohol (96% ethanol) "
    "for a 15% fragrance load, safe beginner strength. "
    "Mix in that order, swirling 20 seconds per layer; cap, shake "
    "30 seconds, label with the date. "
    "Macerate 14 days dark and cool, shaking daily for 7 days, then cure "
    "7 more days untouched; blotter-test days 7, 14, 21, use only after "
    "day 21. "
    "Safety: flammable, keep away from flame and heat; never apply the "
    "undiluted oils, never on broken or irritated skin or near eyes. "
    "Patch test first: 1 spray inside the elbow, wait 24-48 hours, and stop "
    "using it if redness, itching or burning appears. "
    "Store upright, away from children and pets."
)


import os


def output_dir():
    """Directory the grader collects entry.txt from.

    The harness names it in MAKEFUN_OUTPUT_DIR; /output is the documented
    fallback. Never derived from the process working directory.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
