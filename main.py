#!/usr/bin/env python3
"""Beginner Santal 33-inspired kitchen-table formula (stdlib only).

Design: a small 10g concentrate a first-timer can weigh on a 0.01g
scale; pre-diluted violet leaf, orris and ambroxan keep trace
materials measurable, and the 18% dilution is sized for a 10g spray.
"""
import os

TEXT = """SANTAL 33-INSPIRED, BEGINNER 10g CONCENTRATE
Weigh on a 0.01g scale into amber glass, base first.
TOP: cardamom CO2 0.30g; bergamot FCF 0.20g; violet leaf absolute, 10% in alcohol, 0.50g.
HEART: orris butter, 10% in alcohol, 0.80g; Iso E Super 1.20g; cypriol 0.20g.
BASE: Javanol 1.50g; Sandalore 1.00g; Virginia cedarwood 1.40g; ambroxan, 10% in alcohol, 1.00g; Cashmeran 0.50g; leather accord 0.30g; ethylene brassylate musk 0.10g. Total 10.00g.
Stir 2 minutes, cap, rest 48 hours. For 18% eau de parfum, mix 1.80g concentrate + 8.20g perfumer's alcohol (10g spray). Macerate dark/cool 3-4 weeks, shake gently daily in week 1, then weekly; label with date/formula and rest 48h before judging. Expect dry sandalwood, cedar, violet-cardamom lift, soft leather-ambrox drydown.
SAFETY: check each supplier's IFRA limit; keep away from flame/eyes/broken skin. Patch-test 1 spray inside elbow, wait 24-48h; stop if redness/itching. Not for children.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
