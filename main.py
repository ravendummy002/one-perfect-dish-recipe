"""Gudeg Jogja: one perfect Indonesian dish.

Writes the recipe as text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os

RECIPE = """GUDEG JOGJA - Slow-Braised Young Jackfruit, Yogyakarta
Serves 6. 5 hours, mostly hands-off. Sweet, smoky, coconut-rich.

INGREDIENTS
- 1 kg young jackfruit, in chunks; 6 hard-boiled eggs, peeled
- 500 ml thick + 500 ml thin coconut milk
- 300 g chicken thighs; 100 g palm sugar, shaved
- 8 shallots, 5 garlic cloves, 4 candlenuts, 1 tsp coriander
- 2 bay leaves, 3 cm galangal, 2 lemongrass stalks, bruised
- 2 tbsp tamarind water, 1 tbsp salt; 100 g krecek, soaked

STEPS
1. Boil jackfruit 30 min until tender; drain.
2. Blend shallots, garlic, candlenuts and coriander to a paste.
3. In a heavy pot, add jackfruit, paste, palm sugar, bay, galangal, lemongrass, tamarind and salt; cover with thin coconut milk.
4. Simmer on lowest heat 4 hours, lid on, stirring every 30 min, until deep brown and thick.
5. Add thick coconut milk, eggs and chicken; simmer 30 min more until the sauce coats a spoon and the eggs turn brown.
6. Stir in krecek, rest 10 min. Serve hot over steamed rice with sambal.
"""

MAX_CHARS = 1000


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert text.strip(), "recipe text must not be empty"
    assert len(text) <= MAX_CHARS, f"recipe is {len(text)} chars, over {MAX_CHARS}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
