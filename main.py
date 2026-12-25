#!/usr/bin/env python3
"""Write a beginner perfume recipe inspired by Santal 33's public notes."""

import os

ENTRY = """Kitchen-Table Santal: A Beginner's Inspired-By Recipe
Not Le Labo's real formula - an original blend echoing its public sandalwood notes.
For 100.00g: perfumer's alcohol 82.00g; sandalwood oil 5.50g; cedarwood oil 2.50g; ambroxan 10% in DPG 3.00g; iris accord 10% 2.00g; leather accord 10% 1.50g; violet accord 10% 1.00g; papyrus accord 10% 1.00g; dipropylene glycol 1.00g; cardamom oil 0.50g. Total: 100.00g.
1) On a 0.01g scale, weigh DPG and fragrance materials into clean glass; stir until uniform.
2) Add alcohol in three pours, stirring after each; cap tightly.
3) Macerate cool and dark 3-4 weeks, shaking daily week one, then twice weekly. Rest 48 hours, coffee-filter if cloudy, bottle in dark glass; cure 1 more week.
Safety: follow each supplier's IFRA/usage limit, using the lowest. Patch-test one drop inside the elbow, wait 24 hours, and stop if redness, itching, or burning occurs. Never use on broken skin or near eyes; keep from flame, children, and pets."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
