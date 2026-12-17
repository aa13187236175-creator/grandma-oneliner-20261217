"""Grandma's Funniest One-Liner (<=120 chars).

The funniest one-line text a grandma would send, written to entry.txt
in MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

# Grandma voice: all-caps accident, food as love language, and a guilt
# trip folded into one breath — she has already decided for you.
LINE = (
    "SORRY CAPS LOCK STUCK. ANYWAY I MADE SOUP, YOUR FAVORITE. "
    "COME SUNDAY, BRING THAT GIRL, I TOLD THE NEIGHBORS ALREADY."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 120, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)  # no trailing newline: the gate counts every char


if __name__ == "__main__":
    main()
