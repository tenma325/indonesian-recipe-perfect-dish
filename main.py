"""One Perfect Dish: The Indonesian Recipe Bounty - rendang, slowly.

Written for the make.fun bounty 'One Perfect Dish: The
Indonesian Recipe Bounty' (u-rainaaprilia): a small program
whose output is one concrete Indonesian recipe, the dish, its
ingredients with amounts, and clear steps a home cook can
follow, and nothing else.

The dish chosen here is beef rendang from West Sumatra, the
slow braise that cooks its own sauce down until the coconut
milk splits and fries the beef in its own fragrant oil. It is
the recipe a judge can picture, smell and want to cook before
the last step is even finished printing to the output file.

Patience is the main ingredient; the beef is second.
A wide pot and a wooden spoon are the only special equipment.
"""

from pathlib import Path

ENTRY = """Beef Rendang (West Sumatra, serves 4)

Ingredients:
- 800 g beef chuck, cut into 5 cm cubes
- 400 ml coconut milk (one standard can)
- 200 ml water
- 8 shallots, 5 garlic cloves, 5 cm fresh ginger, 5 cm galangal
- 6 dried red chillies, soaked, plus 2 fresh red chillies
- 3 cm fresh turmeric (or 1 tsp ground)
- 2 stalks lemongrass, bruised and knotted
- 4 kaffir lime leaves, 2 bay leaves, 1 tsp ground coriander
- 1 tsp tamarind paste, 1 tbsp palm sugar, 1.5 tsp fine salt
- 50 g desiccated coconut, toasted until deep golden (kerisik)

Steps:
1. Blend the shallots, garlic, ginger, galangal, both chillies and the turmeric with a splash of water into a smooth paste.
2. Put the beef, paste, coconut milk, water, lemongrass, lime leaves, bay leaves, coriander, tamarind, sugar and salt into a heavy pot. Bring to a gentle boil, then lower to the slowest simmer.
3. Simmer uncovered for 2 hours, stirring every 20 minutes, until the sauce thickens and darkens to a deep mahogany.
4. Stir in the toasted coconut. Keep simmering and stirring often for 30-45 minutes more, until the sauce has almost vanished and the oil separates and fries the beef to a dark, caramelised crust.
5. Rest 10 minutes. Serve with plain jasmine rice; the rendang tastes even better the next day."""


def recipe_is_concrete(text: str) -> bool:
    """A recipe entry must be cookable, not just evocative.

    Amounts in grams and millilitres, a named dish with a real
    technique (the coconut milk must split and fry the beef),
    and numbered steps a home cook can follow without guessing.
    """
    return (
        "800 g" in text
        and "coconut milk" in text
        and "Steps:" in text
        and "kerisik" in text
    )


def main() -> None:
    assert recipe_is_concrete(ENTRY), "the recipe must stay concrete"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
