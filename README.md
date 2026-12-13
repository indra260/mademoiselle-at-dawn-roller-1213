# Lychee Sparkle Cap Roller

[![make.fun](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/c/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![Rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/indra260/mademoiselle-at-dawn-roller-1213/rank.svg)](https://make.fun/c/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![Reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/indra260/mademoiselle-at-dawn-roller-1213/reward.svg)](https://make.fun/c/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

## About

Bounty: https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186

A short DIY perfume recipe for the make.fun Coco Mademoiselle copycat
contest: an original inspired-by 10 ml roller built from the public notes —
Sicilian orange and bergamot on top, May rose, jasmine and lychee in the
heart, patchouli, vetiver, vanilla and white musk at the base. Its own idea
is the sparkle cap: two final drops of Sicilian orange added after shaking,
so the last drops in are the first thing you smell. Exactly 30 drops total,
honest craft-store fragrance-oil shopping (lychee, vanilla and white musk
do not come as essential oils), a 10-minute rest instead of long maceration,
a one-drop fix-it fork, and plain skin-safety notes, all inside the
800-character gate.

## Run

```sh
python3 main.py
```

Writes the recipe deterministically to `/output/entry.txt`
(override with the `OUTPUT` environment variable for local checks).
No dependencies, no randomness, no network. Verified by running the
entrypoint twice under grader flags (`python3 -P -s`) and comparing
byte-identical output within the 1-800 character gate.
