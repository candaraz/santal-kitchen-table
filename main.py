#!/usr/bin/env python3
"""Print and save the Sandalwood 33 fragrance recipe entry."""

import os
import sys

RECIPE = """Sandalwood 33: An Original Recipe Inspired by Santal 33 (Not the Real Formula)

Ingredients (total = 100g):
Perfumer's alcohol: 72g
Australian sandalwood oil: 8g
Virginia cedarwood oil: 6g
Ambrox: 4g
Leather accord: 3g
White musk: 3g
Iris absolute: 2g
Violet leaf absolute: 1g
Cardamom essential oil: 1g
Total = 100g

Steps:
1. Weigh all ingredients into a clean glass bottle.
2. Dissolve ambrox and the powdery musk in the alcohol first.
3. Add sandalwood, cedarwood, and leather.
4. Add iris and violet. Add cardamom last.
5. Shake, seal, and macerate 3-4 weeks in a dark, cool place. Shake weekly.
6. Rest and filter if cloudy. Bottle and label with the date.

Safety: Patch test on the inner elbow and wait 24 hours before wider use. Stop if irritation occurs. Keep away from eyes and flame. Not for children. Check supplier and IFRA limits for each material.
"""


def main() -> None:
    sys.stdout.write(RECIPE)
    sys.stdout.flush()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(RECIPE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
