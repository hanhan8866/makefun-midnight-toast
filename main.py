"""Midnight toast recipe entry for the make.fun contest.

Writes the recipe to /output/entry.txt. Stdlib only; the output is a
fixed string, so every run writes the same bytes.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

# One slice of bread, four ordinary pantry ingredients: crunchy peanut
# butter, honey, chili flakes, flaky sea salt. Sweet, salty, creamy,
# with a gentle heat -- the twist is chili on a peanut-butter toast.
RECIPE = """Midnight Fire-Honey Peanut Toast

One thick slice of white bread, toasted until the edges turn golden and crisp. Spread 2 tablespoons of crunchy peanut butter edge to edge, so it melts into the warm crumb. Drizzle 1 tablespoon of honey over the top in slow ribbons. Scatter a pinch of chili flakes and a pinch of flaky sea salt over the honey, so they stick instead of sliding off.

Sweet, salty and creamy, with a gentle heat that blooms at the back of your throat. Five minutes, one slice, and no washing up beyond the knife."""


def entry_text() -> str:
    """Return the recipe exactly as it should be judged."""
    return RECIPE


def main() -> None:
    """Write the entry, creating the output directory first."""
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
