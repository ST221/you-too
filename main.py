"""Writes one product review of being a human to entry.txt.

The output directory is $MAKEFUN_OUTPUT_DIR, or /output when it is unset.
No input, no network: the same line every run.
"""
import os

# v3 (after round 2 ranked v2 368th of 4,030): v2's 3 a.m. "you too" replay
# read as a tired meme and its closing clause took work to parse. v3 frames
# being human as a subscription that auto-renews, and the rating lands on the
# review cliche "would not buy again", turned into "would not be born again".
LINE = (
    "Free trial of my twenties auto-renewed into back pain with no cancel "
    "button; would not be born again, one star."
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
