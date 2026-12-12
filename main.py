"""Donut Duel entry (optimized): brown-butter glazed donuts with nutmeg, 995 chars."""

ENTRY = """Brown-Butter Glazed Donuts (12 rings)
Dough: 500g bread flour, 60g sugar, 7g instant yeast, 8g salt, 1/4 tsp nutmeg, 240ml warm milk (38C), 2 eggs, 60g soft butter, 1 tsp vanilla.
Glaze: 90g butter, 240g icing sugar, 45-60ml milk, 1 tsp vanilla, pinch salt.
1. Whisk dry ingredients. Add milk, eggs, vanilla; knead 5 min. Add butter in bits; knead 8 min until smooth and stretchy (a stretched piece lets light through).
2. Cover, rise 60-75 min until doubled.
3. Roll 1.5cm thick on a floured board. Cut 8cm rings, 3cm holes; proof on floured parchment 30-40 min until puffy — a fingertip dent springs back slowly.
4. Heat 5cm oil to 175C. Fry 3-4 at a time, 60-75 sec per side, deep golden; let oil return to 175C between batches. Drain 2 min.
5. Brown glaze butter 3-4 min until nutty, amber flecks. Off heat whisk in sugar, 45ml milk, vanilla, salt; add milk by spoonfuls until it coats a spoon thickly.
6. Dip warm tops, let excess drip, set 10 min. Pillowy and caramel-nutty; best same day."""


def main():
    # Gate: /output/entry.txt must be 1-1000 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        import os
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
