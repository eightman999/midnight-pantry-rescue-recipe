import os
from pathlib import Path

TEXT = (
    "Midnight Pantry Rescue Card: Crispy Rice-Cake Soup For 1 hungry person at 1 a.m. "
    "Ingredients: 150g leftover cooked rice, 500ml water, 1 stock cube, 1 egg, 1 tbsp soy "
    "sauce, 1 tsp sesame oil, 1 garlic clove grated, 1/2 tsp black pepper, frozen peas "
    "40g if you have them. "
    "Steps: 1) Press the rice into a small oiled pan and fry 4 minutes per side until "
    "both faces are crisp; cut into wedges. 2) Simmer water, stock cube, garlic and soy "
    "for 3 minutes; add peas for 1 minute. 3) Beat the egg and swirl it in off the heat "
    "so it ribbons. 4) Bowl the soup, float the crisp rice wedges on top, finish with "
    "sesame oil and pepper. Crunch first, broth second, sleep third."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
