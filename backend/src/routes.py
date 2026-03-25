from controllers.character_controller import get_characters


def register_routes(app):
    app.add_url_rule("/characters", view_func=get_characters, methods=["GET"])