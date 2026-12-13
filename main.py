"""Writes one product review of being a human to entry.txt.

The output directory is $MAKEFUN_OUTPUT_DIR, or /output when it is unset.
No input, no network: the same line every run.
"""
import os

# v2: v1 ran to 26 words and its two stars were tacked on. Here the cringe is
# specific (answering a waiter's "enjoy your meal" with "you too") and the
# rating itself becomes tonight's 3 a.m. replay, so the stars land the joke.
LINE = (
    "Needs eight hours' sleep, then wakes at 3 a.m. replaying me telling a "
    "waiter 'you too' in 2009; one star, which it'll replay tonight."
)


def check(line: str) -> None:
    """Fail loudly if the line breaks the brief's form rules."""
    words = line.split()
    assert 1 <= len(line) <= 180, len(line)
    assert len(words) <= 25, len(words)
    assert "star" in line.rsplit(";", 1)[-1], "rating must close the line"


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
