"""make.fun entry: Four Words, One Room.

One line (<=140 chars) actually said out loud to a room, regretted instantly.
Four words, spoken in every standup, war room and family kitchen on Earth,
each time with total confidence, each time wrong by about six hours, minimum.
"""

import os

LINE = "This should be quick."  # Famous, and fatal: any project's last calm sentence.


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
