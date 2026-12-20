"""A toddler negotiates bedtime with a loophole.

The toddler concedes nothing: two more stories are demanded, but keeping
eyes closed supposedly makes it "technically" sleeping already, so the
parent is framed as the unreasonable one for objecting. The borrowed
adult word "technically" and the closing "deal?" give it a real
small-negotiator voice in a single line.
"""

import os

LINE = (
    "Okay, two more stories, but I'll keep my eyes closed so "
    "technically I'm already sleeping — deal?"
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 120, "entry must be at most 120 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
