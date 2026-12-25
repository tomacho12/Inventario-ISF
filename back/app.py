from flask import Flask
from flask_cors import CORS
from errores import registrar_manejadores
from rutas.herramientas import herramientas_db
from rutas.movimientos import movimientos_db
from rutas.obras import obras_db
from rutas.estados import estados_db
from rutas.tipos_herramientas import tipo_herramientas_db
from rutas.usuarios import usuarios_db
from rutas.login import auth_db
from rutas.marca import marca_db
from rutas.dashboard import dashboard_db
from rutas.consumibles import consumibles_db
from rutas.tipos_consumibles import tipos_consumibles_db
from rutas.qr import qr_db

app = Flask(__name__)
CORS(app,
    origins="http://127.0.0.1:5002",
    supports_credentials=True)

app.register_blueprint(herramientas_db, url_prefix="/herramientas")
app.register_blueprint(movimientos_db, url_prefix="/movimientos")
app.register_blueprint(obras_db, url_prefix="/obras")
app.register_blueprint(estados_db, url_prefix="/estados")
app.register_blueprint(tipo_herramientas_db, url_prefix="/tiposherramientas")
app.register_blueprint(usuarios_db, url_prefix="/usuarios")
app.register_blueprint(auth_db, url_prefix="/")
app.register_blueprint(marca_db, url_prefix="/marca")
app.register_blueprint(dashboard_db, url_prefix="/dashboard")
app.register_blueprint(consumibles_db, url_prefix="/consumibles")
app.register_blueprint(tipos_consumibles_db, url_prefix="/tiposconsumibles")
app.register_blueprint(qr_db, url_prefix="/qr")

registrar_manejadores(app)


if __name__ == "__main__":
    import sys

    if "--debug" in sys.argv:
        # Servidor de desarrollo de Flask: se reinicia solo al editar el codigo
        app.run("127.0.0.1", port=5001, debug=True)
    else:
        # waitress mantiene abiertas las conexiones entre pedidos: el servidor de
        # desarrollo abre una por pedido, y por el reenvio de puertos de
        # Codespaces/VS Code eso hacia todo mucho mas lento.
        from waitress import serve

        print("Back en http://127.0.0.1:5001 (waitress). Para recarga automatica: python app.py --debug")
        serve(app, host="127.0.0.1", port=5001, threads=8)