from flask import jsonify, request

from re import match

from services.rick_morty_service import search_characters


def get_characters():
    try:
        search = request.args.get("search", "")
        search = validate_search(search)

        characters = search_characters(search)

        return jsonify({"data": characters, "count": len(characters)}), 200
    except ValueError as ve:
        return jsonify({"error": str(ve)}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        print(f"Termino de busqueda: '{search}'")


def validate_search(search: str) -> str:
    if search == "":
        raise ValueError("La búsqueda no puede estar vacía.")

    if len(search) > 50:
        raise ValueError("La búsqueda no puede exceder los 50 caracteres.")

    if not match(r"^[a-zA-Z0-9 .-]+$", search):
        raise ValueError("La búsqueda contiene caracteres no permitidos.")

    return search.strip()