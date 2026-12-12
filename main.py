ENTRY = 'Brown-Butter Glazed Donuts (12 rings)\nDough: 500g bread flour, 60g sugar, 7g instant yeast, 8g salt, 240ml warm milk (38C), 2 eggs, 60g soft butter, 1 tsp vanilla.\nGlaze: 120g butter, 250g icing sugar, 60ml milk, 1 tsp vanilla, pinch salt.\n1. Whisk flour, sugar, yeast, salt. Add milk, eggs, vanilla; knead 5 min. Add butter in bits; knead 8 min until smooth, stretchy, slightly tacky.\n2. Cover, rise 60-75 min until doubled.\n3. Roll 1.5cm thick on floured board. Cut 8cm rings, 3cm holes. Place on floured parchment; cover, proof 30-40 min until puffy; a fingertip dent springs back slowly.\n4. Heat 5cm oil to 175C (a scrap of dough sizzles at once). Fry 3-4 at a time, 60-75 sec per side, deep golden; reheat oil to 175C between batches. Drain on rack 2 min.\n5. Brown glaze butter 3-4 min until nutty, amber flecks. Off heat whisk in sugar, milk, vanilla, salt until glossy.\n6. Dip warm tops in glaze, lift, let excess drip. Set 10 min. Eat same day: pillowy, rich, caramel-nutty.'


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
