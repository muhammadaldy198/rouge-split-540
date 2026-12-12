# SPDX-License-Identifier: MIT
"""Write the redo13 split-batch Baccarat Rouge 540 home recipe to /output/entry.txt."""

import os

TEXT = (
    "Split-batch 540, 10ml at 15%: buy at a perfumery supplier ambroxan 10% solution, cedarwood oil, fir balsam absolute, oakmoss absolute, sugar cane accord, amberwood oil, ambergris tincture, jasmine sambac absolute, saffron tincture, perfumer's alcohol. Bottle one, base: ambroxan 0.45ml, cedarwood 0.15ml, fir balsam 0.12ml, oakmoss 0.08ml, sugar cane 0.15ml (0.95ml). Bottle two, heart and top: amberwood 0.30ml, ambergris 0.15ml, jasmine 0.03ml, saffron tincture 0.07ml, kept small so it lifts, never medicinal (0.55ml). Cap both, dark, 2 weeks at 18-20C, swirl weekly. Pour both into a dark spray bottle, add 8.50ml alcohol (1.50ml oils + 8.50ml = 10.00ml, 15% to wear), rest dark 2 more weeks at 18-20C. Chill fridge 24h, coffee-filter into a clean bottle. Patch-test forearm 24h first, never either bottle neat on skin; two sprays on pulse points, keep off eyes and flame. Store capped, dark, upright. Settled when clear, and a blotter spray ten minutes on reads amberwood first, saffron behind it."
    # ponytail: split-batch rest (base bottle apart from heart-top bottle, alcohol only at the join) is the new mechanism vs alcohol-first, neat-accord, staged and steep-first; sums recomputed in evidence
)


def main() -> None:
    path = "/output/entry.txt"
    # ponytail: the sandbox supplies /output; makedirs keeps a clean local run working too
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)  # no trailing newline: the recipe ends at its last instruction


if __name__ == "__main__":
    main()
