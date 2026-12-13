"""Writes one product review of being a human to entry.txt.

The output directory is $MAKEFUN_OUTPUT_DIR, or /output when it is unset.
No input, no network: the same line every run.
"""
import os

# v5 (after round 4 ranked v4 953rd of 4,683): the tiger/donut contrast made
# the reader do two jokes' work, and the best rank so far (266th) came from a
# line about sleep. v5 keeps the gadget framing with one clean reveal: of the
# three things a newborn can't do, adults fixed walking and talking, never
# sleeping through the night, and the two stars are the two patches.
LINE = (
    "Out of the box it can't walk, talk or sleep through the night, and "
    "forty years later only two got patched; two stars."
)
# The brief says the line closes with the rating, so the stars come last.


def check(line: str) -> None:
    """Fail loudly if the line breaks the brief's form rules."""
    words = line.split()
    assert 1 <= len(line) <= 180, len(line)
    assert len(words) <= 25, len(words)
    assert line.rstrip(".").endswith(("one star", "stars")), "rating must close the line"


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
