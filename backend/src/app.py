from flask import Flask
from flask_cors import CORS

from routes import register_routes


app = Flask(__name__)
CORS(
    app,
    resources={
        r"/characters": {
            "origins": ["http://127.0.0.1:5500", "http://localhost:5500"]
        }
    },
)
register_routes(app)


if __name__ == "__main__":
    app.run(debug=True)