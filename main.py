#!/usr/bin/env python3
"""One-liner entry for make.fun: Your Cat's Name and Why It's Called That.

Writes one line of plain text, at most 280 characters, giving a cat's
name and why it is called that, to /output/entry.txt. The call has a spine: a name, an unannounced arrival, and a punchline
about monthly salmon and unexplained charges.
"""

import os
import re

LINE = ("My cat is called Invoice, because he arrived unannounced, "
        "demanded payment in salmon every month, and refuses to explain "
        "any of the charges.")


def normalize(line: str) -> str:
    """Tighten the layout: collapse any run of whitespace to one space
    and strip the ends, so the stored line is exactly one clean line."""
    return re.sub(r"\s+", " ", line).strip()


def main() -> None:
    line = normalize(LINE)
    # The gate requires 1 to 280 characters of non-whitespace UTF-8 text,
    # exactly one line.
    assert 1 <= len(line) <= 280 and line.strip(), "entry line out of bounds"
    assert "\n" not in line, "must be exactly one line"
    assert "  " not in line, "no doubled spaces"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
