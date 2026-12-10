#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun entry program.

Writes the competition entry text to output/entry.txt (and /output/entry.txt
when the sandbox path exists).
"""
import os

ENTRY = "Moiselle, inspired by, in 100ml alcohol: top 10 bergamot, 6 orange, 4 mandarin, 3 orange blossom; heart 4 rose, 3 jasmine, 2 ylang, 2 mimosa; base 3 patchouli, 2 vanilla, 2 vetiver, 1 tonka, 1 opoponax, 2 musk. Macerate 4 wks, shake daily, filter cold. Patch-test first."

# Why this recipe: it keeps every public note of the scent profile with drop
# counts, plus maceration steps and a patch-test safety note. Gate: 1-280 chars.
assert 1 <= len(ENTRY) <= 280, len(ENTRY)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        repo_out_dir = os.path.join(here, "output")
        os.makedirs(repo_out_dir, exist_ok=True)
        with open(os.path.join(repo_out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
