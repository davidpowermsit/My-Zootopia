import json
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
JSON_FILE = DATA_DIR / "animals_data.json"


def load_animal_data() -> list[dict]:
    animals: list[dict] = []
    try:
        with open(JSON_FILE) as fileobj:
            animals = json.load(fileobj)
    except OSError:
        print("animals_data.json not found")
        animals = []
    except json.JSONDecodeError as err:
        print(f"animals_data.json is not valid JSON: {err}")
        animals = []

    return animals


def display_animal_info(animal: dict) -> None:
    characteristics = animal.get("characteristics", {})
    print("* " * 30)
    print(f"Name: {animal['name']}")
    print(f"Diet: {animal['characteristics']['diet']}")
    print(f"Location: {', '.join(animal['locations'])}")
    print(f"Type: {characteristics.get('type', '')}")
    print("* " * 30)


def main() -> None:
    animal_data = load_animal_data()
    for animal in animal_data:
        display_animal_info(animal)


if __name__ == "__main__":
    main()
