import requests
from utils import cache

RICK_MORTY_API = "https://rickandmortyapi.com/api/character"
COMMON_SPECIES = {"Human", "Alien"}
UNCOMMON_SPECIES = {"Humanoid", "Robot", "Animal", "Unknown"}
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


def calculate_rarity(character, score_only=False):
    if character.get("name") in GODLIKE_CHARACTERS:
        return "godlike" if not score_only else 11

    # CALCULO DE RAREZA BASADO EN ESPECIE, TIPO, LOCACION Y STATUS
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
    if "Earth" not in location_name and location_name not in ("", "Unknown"):
        score += 1

    origin_name = character.get("origin", {}).get("name", "")
    if "Earth" not in origin_name and origin_name not in ("", "Unknown"):
        score += 1

    if character.get("status") == "Dead":
        score += 1

    # Si solo se quiere el score numérico, se devuelve directamente
    if score_only:
        return score

    if score <= 1:
        return "common"
    if score <= 3:
        return "uncommon"
    if score <= 5:
        return "rare"
    return "legendary"


def search_characters(search_term):
    cached = cache.get(search_term)
    if cached is not None:
        return cached

    response = requests.get(RICK_MORTY_API, params={"name": search_term}, timeout=5)

    if response.status_code == 404:
        return []

    response.raise_for_status()

    results = response.json().get("results", [])
    res = [
        {
            "id": c["id"],
            "name": c["name"],
            "status": c["status"],
            "species": c["species"],
            "type": c["type"],
            "origin": c["origin"],
            "location": c["location"],
            "rarity": calculate_rarity(c),
            "rarity_score": calculate_rarity(c, score_only=True),
            "image": c["image"],
        }
        for c in results
    ]
    cache.set(search_term, res)
    return res