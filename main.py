"""Mom Just Learned to Text: The One-Liner — make.fun entry.

Writes one text message (<=120 characters) to /output/entry.txt.
The comedy is in the details a judge brief rewards: all caps she
cannot switch off, a missing apostrophe, doubled question marks,
the redundant sign-off, and the turn — she learned to text mainly
so she can now ignore calls in writing, then immediately demands
an answer anyway.
"""

import os

# 111 characters: under the 120 cap, over the top on purpose.
LINE = (
    "HI THIS IS MOM. I LEARNED TO TEXT SO NOW I CAN IGNORE YOUR "
    "CALLS IN WRITING. WHY ARENT YOU ANSWERING?? LOVE MOM"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Local runs without a writable /output: fall back beside us.
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters -> {path})")


if __name__ == "__main__":
    main()
