import requests

RICK_MORTY_API = "https://rickandmortyapi.com/api/character"


def search_characters(search_term):
    response = requests.get(RICK_MORTY_API, params={"name": search_term}, timeout=5)

    if response.status_code == 404:
        return []

    response.raise_for_status()

    results = response.json().get("results", [])
    return [
        {
            "id": c["id"],
            "name": c["name"],
            "status": c["status"],
            "species": c["species"],
            "type": c["type"],
            "origin": c["origin"],
            "location": c["location"],
            "image": c["image"],
        }
        for c in results
    ]