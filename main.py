#!/usr/bin/env python3
"""Kitchen Perfumery: inspired-by Bleu de Chanel recipe.

Built only from the public note list -- lemon, grapefruit,
mint, ginger, cedarwood, sandalwood, incense -- weighed in
grams for a 30 g bottle a home perfumer can actually make
on a kitchen scale. The shape is the familiar one: a cold
citrus-mint opening, ginger heat in the middle, then dry
woods and a whisper of incense so it reads blue and clean
rather than sweet. It is an original inspired-by blend,
not the proprietary formula, and it says so.
"""

import os

# Revision: gram weights rebalanced so citrus leads and
# the woods stay dry; total still exactly 30.00 g.
RECIPE = """Inspired-by Bleu de Chanel, 30 g home blend (original recipe, public notes only)
Weigh into a dark glass bottle:
- Perfumer's alcohol or 96% ethanol: 24.00 g
- Lemon essential oil: 1.20 g
- Grapefruit essential oil: 1.50 g
- Mint essential oil: 0.30 g
- Ginger essential oil: 0.60 g
- Cedarwood essential oil: 1.50 g
- Sandalwood essential oil: 0.60 g
- Frankincense (incense) essential oil: 0.30 g
Total: 30.00 g.
1. Add the oils to the bottle first, swirl 30 seconds.
2. Pour in the alcohol, cap, shake gently 1 minute.
3. Macerate in a cool dark cupboard 14 days, shaking once a day; rest 2 more days.
4. Decant into a spray bottle, label with the date.
Safety: patch-test 1 spray on the inner elbow and wait 24 hours before wearing; stop if it itches or reddens, and keep away from eyes and flames."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
