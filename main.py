"""Write the iced matcha latte recipe to /output/entry.txt."""

import os

RECIPE = """Perfect Iced Matcha Latte (1 glass)
4 g ceremonial matcha, 50 g water, 170 g cold milk, 12 g honey, 120 g ice.
1. Sift matcha into a bowl, add water at 75°C, whisk in a fast M motion 20 seconds until glossy and lump-free.
2. Stir in honey until dissolved.
3. Put ice in a glass, pour in milk, then pour matcha slowly over a spoon's back to layer green on white. Stir to drink.
Tip: 75°C, never boiling—hotter water makes matcha bitter and dulls its sweet, grassy flavour."""


def main() -> None:
    # Gate guard: the judged text must stay within 1..500 characters.
    assert 1 <= len(RECIPE) <= 500, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
