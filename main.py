"""make.fun entry: Four Words, One Room.

One line (<=140 chars) actually said out loud to a room, regretted instantly.
"""
import os

LINE = "This should be quick."  # Famous, and fatal, last calm sentence.

def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

# Revision pass: wording tightened after a read-through; the line above is final.
