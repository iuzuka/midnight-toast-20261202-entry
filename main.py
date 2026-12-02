#!/usr/bin/env python3
"""Midnight Honey-Butter Crunch Toast — make.fun entry.

Writes the recipe text to /output/entry.txt (UTF-8, mode 0644).
The recipe must be 1-600 characters; the program exits non-zero
if that gate fails. Deterministic: the output is the same bytes on
every run — no network, no randomness, no date/time — so two runs
produce byte-identical files (verified with sha256sum/cmp).
"""

import os
import stat

RECIPE = (
    "Midnight Honey-Butter Crunch Toast\n"
    "\n"
    "One thick slice of white bread, 1 tbsp salted butter, 1 tbsp honey, "
    "a pinch of cinnamon, a pinch of sea salt.\n"
    "\n"
    "Spread the butter on one side, drizzle the honey over it, dust with "
    "cinnamon. Lay the slice butter-side down in a dry pan over medium "
    "heat — no oil, no toaster. In about 2 minutes the honey bubbles "
    "into a crackly golden glaze and the edges go crisp. Flip for "
    "30 seconds, shower with sea salt, and eat it hot while the glaze "
    "still crackles. Salty-sweet, buttery, warm — midnight comfort in "
    "under 4 minutes."
)


def main():
    count = len(RECIPE)
    if not 1 <= count <= 600:
        raise SystemExit(
            f"recipe length {count} characters is outside the 1-600 range"
        )
    out_path = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({count} characters)")


if __name__ == "__main__":
    main()
