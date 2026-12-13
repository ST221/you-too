"""Writes one product review of being a human to entry.txt.

The output directory is $MAKEFUN_OUTPUT_DIR, or /output when it is unset.
No input, no network: the same line every run.
"""
import os

# v4 (after round 3 ranked v3 564th of 4,407, below v2's 266th and 368th):
# the auto-renewing free trial is a joke the whole field tells, and "would
# not ... again" is the most common closing in this contest. v4 reviews one
# specific factory feature, the fear response, which fails both ways at once:
# a tiger-level alarm for an unread email, a warm welcome for a fourth donut.
LINE = (
    "Factory-installed fear treats an unread email like a tiger and a "
    "fourth donut like a friend; two stars."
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
