from flask import jsonify, request

from re import match

from services.rick_morty_service import search_characters

COMMON_SPECIES = {"Human", "Alien"}
UNCOMMON_SPECIES = {"Humanoid", "Robot", "Animal", "unknown"}
RARE_SPECIES = {"Cronenberg", "Disease", "Mythological Creature", "Poopybutthole"}
GODLIKE_CHARACTERS = {
    "Rick Sanchez",
    "Morty Smith",
    "Summer Smith",
    "Beth Smith",
    "Jerry Smith",
    "Birdperson",
    "Mr. Poopybutthole",
    "Evil Morty",
}


def calculate_rarity(character):
    if character.get("name") in GODLIKE_CHARACTERS:
        return "godlike"

    score = 0

    species = character.get("species", "")
    if species in RARE_SPECIES:
        score += 3
    elif species in UNCOMMON_SPECIES:
        score += 2
    elif species not in COMMON_SPECIES:
        score += 3

    if character.get("type"):
        score += 2

    location_name = character.get("location", {}).get("name", "")
    if "Earth" not in location_name and location_name not in ("", "unknown"):
        score += 1

    if character.get("status") == "Dead":
        score += 1

    if score <= 1:
        return "common"
    elif score <= 3:
        return "uncommon"
    elif score <= 5:
        return "rare"
    return "legendary"


def get_characters():
    try:
        search = request.args.get("search", "")

        search = validate_search(search)

        characters = search_characters(search)

        for character in characters:
            character["rarity"] = calculate_rarity(character)
            character["origin"] = character.get("origin", {}).get("name", "unknown")
            character["location"] = character.get("location", {}).get("name", "unknown")

        return jsonify({"data": characters, "count": len(characters)}), 200
    except ValueError as ve:
        return jsonify({"error": str(ve)}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        print(f"Termino de busqueda erroneo: '{search}'")


def validate_search(search: str) -> str:
    if search == "":
        raise ValueError("La búsqueda no puede estar vacía.")

    if len(search) > 50:
        raise ValueError("La búsqueda no puede exceder los 50 caracteres.")

    if not match(r"^[a-zA-Z0-9 .-]+$", search):
        raise ValueError("La búsqueda contiene caracteres no permitidos.")

    return search.strip()