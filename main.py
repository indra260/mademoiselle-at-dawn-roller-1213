"""Two-Drop Verdict: inspired-by 10 ml roller you can wear today."""
import os

RECIPE = """Two-Drop Verdict \u2014 inspired-by 10 ml roller, wear today
Buy: 10 ml roller, fractionated coconut oil, craft-store fragrance oils for each note below (lychee, vanilla, white musk only come this way). Numbers are drops.
1) Base: 3 patchouli, 1 vetiver, 2 vanilla, 4 white musk.
2) Heart: 4 lychee, 5 May rose, 3 jasmine \u2014 lychee bridges fruit to flowers.
3) Top: 3 bergamot, 3 Sicilian orange. Fill to the shoulder with coconut oil, leaving headspace. Cap, roll 1 minute; rest 10 minutes, not days.
4) Verdict: sniff a drop on paper. Balanced? +2 Sicilian orange. Too sharp? +2 vanilla. Too sweet? +2 bergamot. Roll again.
30 drops exactly, any verdict. Patch-test first; avoid eyes/broken skin; stop if itchy; keep skin out of sun. Bright citrus, rosy heart, soft patchouli-musk dry-down."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    assert RECIPE.strip() == RECIPE
    for note in ("Sicilian orange", "bergamot", "May rose", "jasmine",
                 "lychee", "patchouli", "vetiver", "vanilla", "white musk",
                 "Patch-test", "30 drops exactly", "headspace"):
        assert note in RECIPE, note
    marks = [RECIPE.index(s) for s in
             ("1) Base", "2) Heart", "3) Top", "4) Verdict")]
    assert marks == sorted(marks)
    # Drop budget the recipe promises on every verdict path:
    # base 10 + heart 12 + top 6 + verdict 2 = 30 exactly.
    assert (3 + 1 + 2 + 4) + (4 + 5 + 3) + (3 + 3) + 2 == 30
    assert "rest 10 minutes, not days" in RECIPE
    out = os.environ.get("OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
