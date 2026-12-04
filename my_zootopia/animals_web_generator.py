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


def animal_info_list(animal_data: list[dict]) -> str:
    animal_list: str = ""
    for animal in animal_data:
        animal_list += animal_info_card(animal)
    return animal_list


def animal_info_card(animal: dict) -> str:
    characteristics = animal.get("characteristics", {})
    card: str = ""
    card += "<div class='animal_card'>\n"
    card += f"Name: {animal['name']}\n"
    card += f"Diet: {animal['characteristics']['diet']}\n"
    card += f"Location: {', '.join(animal['locations'])}\n"
    card += f"Type: {characteristics.get('type', '')}\n"
    card += "</div>\n"
    return card


def main() -> None:
    animal_data = load_animal_data()
    animals_html = animal_info_list(animal_data)
    print(animals_html)


if __name__ == "__main__":
    main()
