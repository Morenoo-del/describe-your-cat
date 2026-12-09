"""Describe Your Cat in One Line.

Writes one line describing the cat to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when run locally).
"""

import os

ENTRY = (
    "Miso, a one-eyed tabby the colour of burnt toast, holds his 4 a.m. "
    "meeting on my chest about the empty bowl, then knocks my glasses off "
    "the nightstand as his closing statement."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()