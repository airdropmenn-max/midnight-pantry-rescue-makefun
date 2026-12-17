#!/usr/bin/env python3
"""Midnight Pantry Rescue recipe card: writes the entry text.

Stdlib only. Output directory comes from MAKEFUN_OUTPUT_DIR when set,
otherwise /output. The directory is created if missing and never deleted.
"""

import os
from pathlib import Path

ENTRY = """CRISPY TUNA-RICE PATTIES + SRIRACHA MAYO
Serves 1 (4 patties) | 15 min | 1 pan
Mix: 200g cold leftover rice (refrigerated <24h), 110g canned tuna, drained dry, 1 egg (50g), 25g panko or crushed crackers, 1 tsp soy sauce (5ml), 1/2 tsp garlic powder, 1/4 tsp black pepper, 30g frozen peas.
Sauce: 2 tbsp mayonnaise (30g) + 2 tsp sriracha (10g) + 1 tsp bottled lemon juice (5ml).
1. Rest mix 3 min (stir sauce meanwhile); wet hands, form 4 patties, 105g each, 2cm thick. Cold-rice starch + egg binds; no flour.
2. Heat 1 tbsp oil (15ml) in a nonstick pan on medium-high until shimmering.
3. Fry undisturbed 3-4 min per side until deep gold, centre 75°C; drain 1 min.
4. Spoon sauce over: hot crisp patties, cool spicy mayo.
Pro tip: squeeze tuna in a sieve until no liquid drips — wet tuna steams the crust soft and patties slump before the egg sets; the crust releases cleanly only once its surface dries."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
