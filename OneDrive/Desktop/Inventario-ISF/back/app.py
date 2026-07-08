from flask import Flask
from flask_cors import CORS
from rutas.herramientas import herramientas_db

app = Flask(__name__)
CORS(app)

app.register_blueprint(herramientas_db, url_prefix="/herramientas")


if __name__ == "__main__":
    app.run("127.0.0.1", port="5001", debug=True)