import json
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
JSON_FILE = DATA_DIR / "animals_data.json"
HTML_TEMP_FILE = DATA_DIR / "animals_template.html"
HTML_FILE = DATA_DIR / "animals.html"
PLACEHOLDER = "__REPLACE_ANIMALS_INFO__"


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
    cards = "".join(animal_info_card(a) for a in animal_data)
    return cards


def animal_info_card(animal: dict) -> str:
    characteristics = animal.get("characteristics", {})
    name = animal.get("name", "")
    diet = characteristics.get("diet", "")
    locations = ", ".join(animal.get("locations", []))
    animal_type = characteristics.get("type", "")

    card = '<li class="cards__item">\n'
    card += f'  <div class="card__title">{name}</div>\n'
    card += '  <ul class="card__details">\n'
    card += f"    <li><strong>Diet:</strong> {diet}</li>\n"
    card += f"    <li><strong>Location:</strong> {locations}</li>\n"
    if animal_type:
        card += f"    <li><strong>Type:</strong> {animal_type}</li>\n"
    card += "  </ul>\n"
    card += "</li>\n"
    return card


def main() -> None:
    animal_data = load_animal_data()
    animal_list_items = animal_info_list(animal_data)
    output = f'<ul class="cards">\n{animal_list_items}</ul>'

    #  Make a copy of the template
    with open(HTML_TEMP_FILE) as fileobj:
        template = fileobj.read()

    # replace the placeholder text with the htmn output
    final_doc = template.replace(PLACEHOLDER, output)

    with open(HTML_FILE, "w") as writeobj:
        writeobj.write(final_doc)


if __name__ == "__main__":
    main()
