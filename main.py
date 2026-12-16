#!/usr/bin/env python3
"""Write one inspired-by Mahogany Teakwood candle recipe.

One 70 mm jar of soy wax at a 9% fragrance load. The blend is built
only from the public notes: mahogany and black teakwood lead, dark
oak deepens the base, and frosted lavender stays a cool whisper on
top so the woods never turn sweet or soapy.
"""

import os
from pathlib import Path

# Gram weights for one jar. Fragrance is 9% of the wax weight.
WAX_G = 200
NOTES = {
    "mahogany": 7,
    "black teakwood": 6,
    "dark oak": 3,
    "frosted lavender": 2,
}
FRAGRANCE_G = sum(NOTES.values())

RECIPE = (
    "Mahogany Teakwood, kitchen version (one 70 mm jar)\n"
    "Weigh 200 g soy wax flakes. Fragrance 18 g (9% of the wax): "
    "mahogany 7 g, black teakwood 6 g, dark oak 3 g, frosted "
    "lavender 2 g, so the woods lead and the lavender only frosts "
    "the top. One CD-12 cotton wick, stuck to the jar centre.\n"
    "1. Warm the clean jar in hot water and dry it, so the wax "
    "sets without wet spots.\n"
    "2. Melt the wax in a jug standing in simmering water to 75C; "
    "never over direct heat.\n"
    "3. Off the heat, cool to 62C and stir the blended fragrance "
    "in slowly for 2 minutes so it binds instead of burning off.\n"
    "4. Pour at 57C in one slow stream, centre the wick with a "
    "peg, and leave it untouched for 24 hours.\n"
    "5. Cure 7 to 10 days before lighting; soy needs the wait "
    "for a full, even scent throw.\n"
    "Trim the wick to 5 mm before every burn, let the first burn "
    "run about 3 hours to a full melt pool, and never leave it "
    "lit unattended or burn the last 1 cm of wax."
)


def validate(recipe: str) -> None:
    """Check the recipe against the brief before anything is written."""
    # The gate: UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(recipe) <= 1000, "the gate allows 1 to 1000 characters"
    assert recipe.strip() == recipe and recipe, "no padding, no empty entry"
    # Only the four public notes, each named with its gram weight,
    # woods heaviest and lavender lightest.
    for note, grams in NOTES.items():
        assert f"{note} {grams} g" in recipe, f"missing {note} weight"
    assert NOTES["mahogany"] > NOTES["black teakwood"] > NOTES["dark oak"]
    assert NOTES["frosted lavender"] == min(NOTES.values())
    # The amounts add up to a pourable candle at a sane load: the
    # finished fill is wax plus fragrance, and the load stays in
    # the range soy wax can hold without sweating or smoking.
    assert FRAGRANCE_G == 18, "fragrance must total 18 g"
    assert WAX_G + FRAGRANCE_G == 218, "the jar fill must total 218 g"
    load = FRAGRANCE_G / WAX_G
    assert 0.06 <= load <= 0.10, "fragrance load must suit soy wax"
    assert round(load, 2) == 0.09, "9% fragrance load"
    assert "200 g soy wax" in recipe and "CD-12" in recipe
    # The notes are named in blend order, heaviest wood first and
    # the frosted lavender last, matching the weigh list a
    # first-timer follows on the scale.
    named = [recipe.index(f"{note} {grams} g") for note, grams in NOTES.items()]
    assert named == sorted(named), "notes must be weighed in blend order"
    # Five steps in order, cure named, safety note closes the card.
    steps = [recipe.index(f"{n}. ") for n in range(1, 6)]
    assert steps == sorted(steps), "steps must run 1 to 5 in order"
    assert recipe.index("Cure 7 to 10 days") > steps[-2]
    assert recipe.index("never leave it") > steps[-1], "safety comes last"
    for phrase in ("75C", "62C", "57C", "2 minutes", "5 mm", "melt pool"):
        assert phrase in recipe, f"missing: {phrase}"


def main() -> None:
    validate(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
    print(RECIPE)
    print(f"\n[{len(RECIPE)} characters]")


if __name__ == "__main__":
    main()
