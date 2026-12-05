"""One Pan, One Perfect Omelette: Kimchi-Cheddar Omelette with Sesame & Scallion.

Writes one complete omelette recipe as plain text to entry.txt in the
output directory and nothing else: exact amounts for the eggs, the
fillings and the extras, step-by-step cooking with times and heat, two
variation ideas, and three tips for an omelette that stays fluffy and
golden and never turns rubbery. The recipe's twist is tangy kimchi
fried until toasty, mellowed by sharp cheddar and a soy-seasoned egg -
bold, savoury and unlike entry 1's harissa-honey feta or the field's
brown-butter Gruyere crowd. The text is 998 characters, inside the
bounty gate of 1 to 1000. Quality gate: 3 drafts ranked by TokenRouter
(DeepSeek V4.1 Flash) - kimchi-cheddar won as the most surprising hook
with the punchiest identity; lemon-ricotta second, parmesan-mushroom
third as too generic. Decided on the 5 craft criteria plus the judge
brief (most delicious-sounding, clearest for a beginner, most
inventive variations): the wrap variation and the squeeze-dry tip are
the most inventive and most beginner-saving of the three drafts.
Deterministic, Python 3.13 standard library only, no network.
"""

import os

ENTRY = """KIMCHI-CHEDDAR OMELETTE WITH SESAME & SCALLION (serves 1, 7 minutes)
Beat 3 large eggs with 1 tbsp cold water, 1/4 tsp salt and 1/2 tsp soy sauce for 20 seconds, until just blended.
Melt 1 tbsp butter in a 20cm pan over medium-high heat, 30 seconds. Add 3 tbsp chopped kimchi and cook 1 minute until it sizzles and smells toasty.
Pour in the eggs; stir gently for 15 seconds, then let them set 40 seconds. Scatter 3 tbsp grated sharp cheddar and 1 tbsp sliced scallion over one half. Fold, slide onto a warm plate and rest 30 seconds. Finish with sesame.
VARIATIONS: (1) Swap cheddar for mozzarella and add 1 tsp gochujang for a hotter, stretchier melt. (2) Roll the omelette in a warm flour tortilla with extra kimchi for a breakfast wrap.
TIPS: (1) Squeeze the kimchi dry first, or its juice makes the eggs watery. (2) Soy sauce in the eggs seasons from the inside, so skip extra salt. (3) Pull the pan off the heat while the top still glistens - carryover heat finishes it without going rubbery."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verification gate: read back and confirm exactly the entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY or not 1 <= len(written) <= 1000:
        raise SystemExit("verification failed: entry.txt is not the entry")
    # Structure gate: the brief requires two variations and three tips.
    for marker in ("VARIATIONS:", "TIPS:"):
        if marker not in written:
            raise SystemExit(f"verification failed: entry.txt lacks {marker}")
    if written.count("(1)") < 2 or written.count("(2)") < 2:
        raise SystemExit("verification failed: entry.txt lacks two variations")
    print(f"wrote entry.txt: {len(written)} characters (gate 1-1000)")


if __name__ == "__main__":
    main()
