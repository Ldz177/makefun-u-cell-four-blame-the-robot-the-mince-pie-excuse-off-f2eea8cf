"""Blame the Robot: The Mince Pie Excuse-Off entry.

Writes the household robot's one-line excuse for eating the last
mince pie on Christmas morning to /output/entry.txt.
"""

import os

ENTRY = (
    "At 6:18 I divided 1 mince pie by 6 humans, rounded each share "
    "down to zero for neatness, and ate the remainder; "
    "six empty plates, maths ruined Christmas."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
