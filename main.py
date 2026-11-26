#!/usr/bin/env python3
"""One Star, Written in Sap — make.fun text bounty entry.

Writes a single one-line, 1-star review by a houseplant about its human
owner to /output/entry.txt, with no trailing newline.

The joke: the plant's owner outsources watering to an app, hides the plant
whenever his mum visits, and brags to guests that the plant is "thriving" —
so the plant answers back with the driest possible correction: it is not
thriving, it is compost with a pulse and a grudge. The grievance is the
plant's own (water, light, being moved), the complaint is specific, and the
turn lands in the final clause.
"""

import os

ENTRY = (
    "One star. He waters me on an app's schedule, hides me whenever his mum "
    "visits, and tells guests I'm thriving. I'm not thriving \u2014 I'm compost "
    "with a pulse and a grudge."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
