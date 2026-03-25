import requests

BASE_URL = "https://rickandmortyapi.com/api/character"
LOCATION_URL = "https://rickandmortyapi.com/api/location"


def fetch_all_characters():
    characters = []
    url = BASE_URL

    for _ in range(30):  # Limitar a 10 iteraciones para evitar loops infinitos
        print(f"Fetching: {url}")
        response = requests.get(url)

        if response.status_code != 200:
            raise Exception(f"Error de fetching: {response.status_code}")

        data = response.json()

        characters.extend(data.get("results", []))
        url = data.get("info", {}).get("next")

    return characters


def fetch_all_locations():
    locations = []
    url = LOCATION_URL

    while url:
        print(f"Fetching: {url}")
        response = requests.get(url)

        if response.status_code != 200:
            raise Exception(f"Error de fetching: {response.status_code}")

        data = response.json()
        locations.extend(data.get("results", []))
        url = data.get("info", {}).get("next")

    return locations


def extract_unique_values(characters):
    species_set = set()
    type_set = set()

    for char in characters:
        species = char.get("species")
        if species:
            species_set.add(species)

        type_value = char.get("type")
        if type_value:
            type_set.add(type_value)

    return {
        "species": sorted(species_set),
        "types": sorted(type_set),
    }


def main():
    characters = fetch_all_characters()
    locations = fetch_all_locations()

    print(f"\nPersonajes obtenidos: {len(characters)}\n")
    print(f"\nLocaciones obtenidas: {len(locations)}\n")

    unique_data = extract_unique_values(characters)

    print("=== ESPECIES ===")
    for s in unique_data["species"]:
        print(s)

    print("\n=== TIPOS ===")
    for t in unique_data["types"]:
        print(t)

    print("=== TODAS LAS LOCACIONES ===")
    for loc in locations:
        print(f"{loc['name']} (Tipo: {loc['type']}, Dimensión: {loc['dimension']})")


if __name__ == "__main__":
    main()