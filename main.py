"""Madam Moiselle perfume — DIY "inspired by" recipe entry.

Writes one short DIY recipe (279 characters) to /output/entry.txt.

Stdlib only. Deterministic: the output is a fixed string, no randomness,
no network, no clock, no file reads outside this repository.
"""

import os

RECIPE = (
    "Madam Moiselle-inspired: 30ml alcohol; drops: top orange 4, mandarin 3, "
    "bergamot 3, orange blossom 2; heart Turkish rose 3, jasmine 3, "
    "ylang ylang 2, mimosa 2; base patchouli 2, white musk 2, vanilla 2, "
    "vetiver, tonka, opoponax 1 ea. Macerate 4 wks; filter. "
    "Patch-test; avoid sun"
)

# The gate requires /output/entry.txt to be UTF-8 text of 1 to 280
# characters, not only whitespace. The recipe is 279 ASCII characters and
# is written with no trailing newline so the file holds exactly that.
assert 1 <= len(RECIPE) <= 280
assert RECIPE.strip() == RECIPE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
