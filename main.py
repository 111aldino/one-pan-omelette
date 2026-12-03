import os

TEXT = """One Pan, One Perfect Omelette (serves 1)

INGREDIENTS: 3 large eggs, 1 tbsp milk, 1/4 tsp salt, pinch black pepper, 1 tsp butter, 1/3 cup shredded cheddar, 2 tbsp diced tomato, 1 tbsp chopped chives.

STEPS:
1. Whisk eggs, milk, salt, pepper 30 sec until foamy.
2. Heat 8-inch nonstick pan on medium-low 1 min; melt butter until foaming, not brown.
3. Pour eggs; gently stir 20 sec, then let set 30 sec. Tilt pan so runny egg fills gaps.
4. Sprinkle cheese+tomato on half; cover 30 sec until cheese melts, top still slightly glossy.
5. Fold in half, slide onto warm plate, rest 1 min. Top with chives.

VARIATIONS:
A) Smoky Garden: smoked gouda, 2 tbsp sauteed mushrooms+spinach, tiny pinch smoked paprika.
B) Sunrise Fiesta: pepper jack, 1 tbsp diced jalapeno, 2 tbsp corn, hot-sauce drizzle.

TIPS:
1. Room-temp eggs + whisked air = fluffy.
2. Low heat keeps it golden, never browned.
3. Pull off heat while slightly soft - carryover heat finishes it, no rubbery texture."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
