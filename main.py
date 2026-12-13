"""Lychee Sparkle Cap: inspired-by 10 ml roller you can wear today."""
import os

RECIPE = """Lychee Sparkle Cap \u2014 inspired-by 10 ml roller, wear it today
Buy: 10 ml roller, fractionated coconut oil, craft-store fragrance oils in the notes below (lychee, vanilla and white musk only come this way).
1) Base in bottle: 3 patchouli, 1 vetiver, 2 vanilla, 4 white musk.
2) Heart: 4 lychee, 5 May rose, 3 jasmine \u2014 lychee bridges fruit to flowers.
3) Top: 3 bergamot, 3 Sicilian orange. Fill with coconut oil, cap, roll 1 minute. Rest 10 minutes, not days.
4) Sparkle cap: reopen, add 2 more Sicilian orange last, roll again \u2014 the final drops are the first thing you smell.
30 drops total. Too sharp? +1 vanilla. Too sweet? +1 bergamot. Patch-test a dot first; avoid eyes/broken skin; stop if itchy. Bright citrus, rosy heart, soft patchouli-musk dry-down."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    assert RECIPE.strip() == RECIPE
    for note in ("Sicilian orange", "bergamot", "May rose", "jasmine",
                 "lychee", "patchouli", "vetiver", "vanilla", "white musk",
                 "Patch-test", "30 drops"):
        assert note in RECIPE, note
    marks = [RECIPE.index(s) for s in
             ("1) Base", "2) Heart", "3) Top", "4) Sparkle cap")]
    assert marks == sorted(marks)
    # Drop budget the recipe promises: base 10 + heart 12 + top 6 + cap 2.
    assert (3 + 1 + 2 + 4) + (4 + 5 + 3) + (3 + 3) + 2 == 30
    assert "Rest 10 minutes, not days" in RECIPE
    out = os.environ.get("OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
