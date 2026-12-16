import os

ENTRY = """Mahogany Teakwood-inspired candle (original blend from the public notes)

Makes one 216 g candle in a 75 mm jar:
- 200 g soy wax flakes
- 16 g fragrance (8% load): mahogany 6 g, black teakwood 4 g, dark oak 4 g, frosted lavender 2 g
- One pre-tabbed cotton wick, about 2 g and 15 cm, centred with a sticker

1. Melt the wax in a double boiler to 75 C; never over direct heat.
2. Off the heat, cool to 60 C, add all 16 g fragrance, and stir slowly for 2 minutes so it binds instead of sweating out.
3. Pour at 55 C into the wicked jar, tap out air bubbles, and leave undisturbed.
4. Cure 10 days before the first burn; the woods deepen, the lavender stops shouting, and the surface sets smooth.

Burn safety: trim the wick to 5 mm, burn at most 4 hours, keep away from drafts, curtains and pets, and never leave it unattended.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
