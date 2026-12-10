#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — make.fun entry.

Writes the recipe (994 characters) to /output/entry.txt, the file the
program/v1 harness grades and the judge reads. Deterministic, stdlib only,
no input, no network. The gate requires 1-1000 characters of UTF-8 text,
so the recipe is kept short on purpose: every word has to earn its place
against the judge's criteria (notes, proportions, order, maceration,
dilution, safety).
"""

import os

RECIPE = """Sauvage at Home: DIY Eau de Parfum (20%) - an original inspired-by blend.

Concentrate (10.00 g; weigh on a 0.01 g scale): Calabrian bergamot 2.40 g, Sichuan pepper 0.60 g; lavender 1.80 g, star anise 0.50 g; ambroxan crystals 1.20 g, vanilla absolute 1.20 g, Iso E Super 1.50 g, Atlas cedarwood 0.80 g.

1. Dissolve ambroxan in Iso E Super, 40 C water bath, no flame, until clear (~5 min). 2. Stir in vanilla, then cedarwood. 3. Stir in lavender, then star anise. 4. Stir in bergamot, then pepper last. 5. Seal; macerate concentrate 48 h, cool and dark. 6. Dilute: 10.0 g concentrate + 40.0 g perfumer's alcohol = 20% EDP. 7. Macerate 21 days, shake daily in week 1. 8. Chill 24 h at ~4 C, filter, rest 48 h before use.

Safety: bergapten-free (FCF) bergamot only - regular bergamot is phototoxic. Patch test one spray on inner forearm, wait 48 h. Alcohol is flammable: no flame or smoking; ventilate while mixing. Store in amber glass, cool and dark; use within 12 months, away from children."""


def main() -> None:
    # Gate: /output/entry.txt must be 1-1000 characters of UTF-8 text.
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
