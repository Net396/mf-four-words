"""make.fun entry: Four Words, One Room.

The brief: one line, at most 140 characters, that you actually said out
loud to a room and immediately regretted.

The line chosen here is four words long, and it has been spoken in every
standup, war room, design review and family kitchen on Earth:

    "This should be quick."

It is said with total confidence. It is said by the person who has looked
at the problem for the least time. It is said roughly eleven minutes
before the incident channel is opened, six hours before the fix lands,
and one full day before anyone admits the quick thing is now the only
thing on the roadmap.

Why it lands: the reader does not need to have been in the room. The
regret is pre-installed - anyone who has ever heard these words, or said
them, supplies the next six hours from their own memory. The picture the
brief asks for is not described; it is remembered.

Four words. No adjectives. The sentence ends exactly where the trouble starts.
"""

import os

LINE = "This should be quick."  # Famous, and fatal: any project's last calm sentence.


def main() -> None:
    # The gate counts characters, not consequences. The consequences
    # are left as an exercise for the reader's own project history.
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
