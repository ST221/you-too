"""Writes one product review of being a human to entry.txt.

The output directory is $MAKEFUN_OUTPUT_DIR, or /output when it is unset.
No input, no network: the same line every run.
"""
import os

# v6 (after round 5 ranked v5 1043rd of 4,909): every rewrite since v1 has
# ranked lower (266 -> 564 -> 953 -> 1043). The clever ones (auto-renewing
# trial, tiger vs donut, "two got patched") make the reader count or decode.
# A first draft this run ("thirty years of software upgrades and the hardware
# still creaks when I stand up") was a stock aging joke with the stars bolted
# on. v1's 3 a.m. replay of saying "you too" to a waiter is the one moment
# every reader has lived, so v6 returns to it, trimmed so the rating closes
# the line as the brief asks.
LINE = (
    "Needs eight hours' sleep, then wakes at 3 a.m. to replay me telling "
    "a waiter 'you too' in 2009; one star."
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
