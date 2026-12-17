"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single excuse line to entry.txt in the output directory.
The gate wants UTF-8 text of 1 to 140 characters, not only whitespace.
"""

import os

# The excuse: a very confident goose. Setup, then the punchline lands
# on his confidence — ridiculous, but anyone who has met a goose
# believes it instantly, and it is easy to say to a manager.
EXCUSE = (
    "Sorry I'm late: a goose blocked my driveway. "
    "He had right of way and the confidence to enforce it."
)


def main() -> None:
    # Gate guard: one line, 1..140 characters, not only whitespace.
    line = " ".join(EXCUSE.split())
    if not 1 <= len(line) <= 140 or not line.strip():
        raise ValueError("excuse line outside the 1..140 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
