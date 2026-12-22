"""Write the dating-profile line this fridge would write about its owner.

The joke is built from specific fridge contents (four mustards, the
mystery Tupperware) and ends on the punchline, so the whole entry is
one sentence that fits the 200-character gate.
"""

import os

LINE = (
    "Opens up only at 2 a.m., keeps four open mustards for emergencies and a "
    "mystery Tupperware from March; swipe right if you'll throw it out "
    "before it achieves sentience."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
