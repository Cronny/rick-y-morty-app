from flask import jsonify, request

from re import match

from services.rick_morty_service import search_characters


def get_characters():
    try:
        search = request.args.get("search", "")

        try:
            search = validate_search(search)
        except ValueError as ve:
            return jsonify({"error": str(ve)}), 400

        characters = search_characters(search)

        return jsonify({"data": characters, "message": "TODO: implementar respuesta real"}), 200
    except Exception:
        # TODO: reemplazar por logging y manejo de errores real
        return jsonify({"error": "TODO: implementar manejo de errores"}), 500


def validate_search(search: str) -> str:
    if search == "":
        raise ValueError("La búsqueda no puede estar vacía.")

    if len(search) > 50:
        raise ValueError("La búsqueda no puede exceder los 50 caracteres.")

    if not match("^[a-zA-Z0-9 ]+$", search):
        raise ValueError("La búsqueda contiene caracteres no permitidos.")

    return search.strip()