"""One Pack, One Seriously Upgraded Bowl — entrypoint.

Writes the upgraded instant-noodle recipe (with amounts, timed steps,
two variations and three tips) to the entry output file.
"""
import os

RECIPE = (
    "RAMEN ROYALE (1 pack, leveled up)\n"
    "Broth boost: noodle seasoning + 1 tsp soy sauce, 1 tsp sesame oil, 1/2 tsp sugar, 1 clove garlic grated, chili flakes.\n"
    "Protein: 100 g chicken thigh, sliced thin. Veg: 1 handful bok choy, 2 tbsp corn, 1 spring onion. Egg: 1, boiled 6.5 min, halved. Toppings: nori, sesame seeds, extra chili oil.\n"
    "Steps: 1) Boil 550 ml water (0:00). 2) Egg in, 6.5 min, then ice water (0:10). 3) Same pot: chicken, 2 min (0:20). 4) Noodles + seasoning mix, 3 min (2:20). 5) Bok choy + corn, 1 min (5:20). 6) Bowl it: noodles, broth, chicken, egg, toppings (6:30).\n"
    "Variations: Spicy — double chili + a spoon of sambal. Budget — swap chicken for a second egg and tofu scraps.\n"
    "Tips: 1) Never boil the sesame oil; stir it in last. 2) Undercook noodles by 30 seconds; they finish in the broth. 3) Peel the egg under running water for a clean white."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
