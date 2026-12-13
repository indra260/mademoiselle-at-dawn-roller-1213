"""Mademoiselle at Dawn: inspired-by 10 ml roller recipe, base-first."""
import os

RECIPE = """Mademoiselle at Dawn \u2014 inspired-by 10 ml roller (not a copy)
You need: 10 ml roller bottle, fractionated coconut oil, fragrance/essential oils below, small funnel.
1) Base first, into bottle: 4 drops patchouli, 2 vetiver, 3 vanilla, 4 white musk.
2) Heart: 5 May rose, 4 jasmine, 3 lychee \u2014 the lychee is the bridge, carrying citrus into the flowers.
3) Top last, doubled so it survives the oil: 6 Sicilian (sweet) orange, 5 bergamot FCF.
4) Top up with coconut oil, cap, roll between palms 1 minute. Rest 48 hours, shake daily; test on wrist.
Safety: patch-test 24 hours first; avoid eyes/broken skin; stop if irritated. FCF bergamot avoids sun sensitivity. Makes one beginner blend: bright citrus, rosy heart, soft patchouli-musk dry-down."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    assert RECIPE.strip() == RECIPE
    for note in ("Sicilian", "bergamot", "May rose", "jasmine", "lychee",
                 "patchouli", "vetiver", "vanilla", "white musk",
                 "patch-test"):
        assert note in RECIPE, note
    # Ordered build: base, then heart, then top, then rest and safety.
    marks = [RECIPE.index(s) for s in
             ("1) Base", "2) Heart", "3) Top", "4) Top up", "Safety:")]
    assert marks == sorted(marks)
    out = os.environ.get("OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
