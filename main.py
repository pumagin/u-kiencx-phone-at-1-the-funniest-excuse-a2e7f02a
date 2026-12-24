"""Phone at 1%: the phone pleads its case in one line.

The excuse pairs what drained the phone -- max brightness and an
endless reel of cat videos -- with the bargain it strikes at 1%.
"""

import os

# The phone's defence: what drained it, gasped in one breath.
GRIEVANCE = "I carried max brightness and your 4K cat videos all day"

# The bargain it offers with its final percent.
BARGAIN = "plug me in, or my last 1% reads your screen-time report at my funeral"

MAX_CHARS = 140


def excuse() -> str:
    """One line, phone-voiced, punch last."""
    line = f"{GRIEVANCE} — {BARGAIN}."
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(excuse() + "\n")


if __name__ == "__main__":
    main()
