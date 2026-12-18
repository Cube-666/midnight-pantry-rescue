"""Midnight Pantry Rescue Recipe Cards.

Writes one structured midnight recipe card (ingredients with exact
ratios, a step-by-step method and one pro tip) to /output/entry.txt,
as the bounty harness expects. The card is 600-950 characters.
"""

from pathlib import Path

CARD = """\
MIDNIGHT MISO-BUTTER NOODLES — 10 min, feeds 1

INGREDIENTS (cupboard/fridge staples)
1 pack instant ramen (85 g, keep seasoning sachet)
1 tbsp butter · 1 tbsp miso (or 2 tsp soy) · 1 tsp sugar
1/2 tsp chilli flakes · 1 tsp sesame oil · black pepper
1 egg · 80 g frozen peas (or 2 sliced spring onions)

METHOD
1. Boil 600 ml water. Cook noodles 2 min, 1 min less than packet says. Peas in for last 60 seconds.
2. In your eating bowl, mash butter, miso, sugar, chilli and half the seasoning into a paste.
3. Stir in 4 tbsp hot noodle water until glossy. Drain noodles, saving a mug of their water.
4. Add noodles and peas. Toss 30 seconds, loosening with noodle water 1 tbsp at a time until strands shine.
5. Top with a fried or 6.5-minute soft egg, halved, plus sesame oil and pepper.

PRO TIP: Never drain all the noodle water. Its starch turns butter and miso into glossy sauce that clings instead of pooling: takeaway, not soup.
"""


def main() -> None:
    text = CARD.strip()
    assert 600 <= len(text) <= 950, f"card is {len(text)} characters"
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
    except OSError:
        target = Path("entry.txt")
        target.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"\n[{len(text)} characters -> {target}]")


if __name__ == "__main__":
    main()
