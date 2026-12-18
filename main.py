import os
from pathlib import Path

TEXT = (
    "Midnight Pantry Rescue: Garlic Butter Noodles "
    "Serves 1. Ingredients: 100g dried noodles, 30g butter, 3 garlic cloves minced, "
    "1 tbsp soy sauce, 1 tsp sugar, 1/2 tsp chilli flakes, 2 tbsp noodle water, "
    "spring onion if any. "
    "Steps: 1) Boil noodles in salted water until just tender; save 2 tbsp water. "
    "2) Melt butter on low, add garlic 1 minute until golden, not brown. "
    "3) Add soy, sugar, chilli and noodle water; swirl into a glossy sauce. "
    "4) Toss noodles through for 1 minute. Eat straight from the pan at midnight, "
    "standing up, as tradition demands."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
