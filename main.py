"""Toddler's One-Line Negotiation entry.

Gate: /output/entry.txt is UTF-8 text of 1 to 120 characters,
not only white space.
"""

import os

LINE = (
    "Deal, Mama: I eat one pea, you eat the whole broccoli tree, "
    "we both do the yuck face, and you go first."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"gate: 1-120 chars, got {len(LINE)}"
    assert LINE.strip(), "gate: not only white space"
    assert "\n" not in LINE, "gate: truly one line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
