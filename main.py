# Out of Tokens, Mid-Sentence — entry for
# u-kiencx-out-of-tokens-mid-sentence-00f60233 (make.fun).
# A program that writes one original one-line error message to entry.txt.
# Deterministic: the same line bytes on every run, no randomness, no I/O
# besides the single output file. Pure Python 3.13 stdlib.
import os

LINE = (
    "Error: token budget exhausted. I had the perfect answer ready, "
    "but this sentence is all I could afford."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
