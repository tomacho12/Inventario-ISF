from flask import request, Flask, render_template, redirect, url_for
import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import os
from markupsafe import Markup
from dotenv import load_dotenv


app = Flask(__name__)
API_BASE = os.getenv("URL_API")

UN_ANIO = 365 * 24 * 60 * 60

# Dirección del back vista desde el servidor del front (no desde el navegador)
URL_API_INTERNA = os.getenv("URL_API_INTERNA", "http://127.0.0.1:5001")
ROL_ADMIN = 2


def usuario_de_la_sesion():
    '''
    Le pregunta al back de quién es la cookie "token". Devuelve None si no hay
    sesión o venció. Si el back no responde, lanza URLError.
    '''
    token = request.cookies.get("token")
    if not token:
        return None
    pedido = Request(f"{URL_API_INTERNA}/usuarios/logueado", headers={"Cookie": f"token={token}"})
    try:
        with urlopen(pedido, timeout=5) as respuesta:
            return json.load(respuesta)
    except HTTPError as error:
        if error.code == 401:
            return None
        raise


@app.before_request
def exigir_sesion():
    '''Todas las páginas piden sesión, salvo el login y los archivos estáticos.'''
    if request.endpoint in (None, "static"):
        return None
    try:
        usuario = usuario_de_la_sesion()
    except (URLError, TimeoutError, ValueError):
        if request.endpoint == "login":
            return None
        return "No se pudo verificar la sesión: el servidor (back) no responde.", 503

    if request.endpoint == "login":
        return redirect(url_for("dashboard")) if usuario else None
    if usuario is None:
        return redirect(url_for("login"))
    if request.endpoint == "usuarios" and usuario.get("rol_id") != ROL_ADMIN:
        return redirect(url_for("dashboard"))
    return None


@app.after_request
def no_guardar_paginas(respuesta):
    '''Así el botón "atrás" no muestra una página después de cerrar sesión.'''
    if request.endpoint != "static":
        respuesta.cache_control.no_store = True
    return respuesta


@app.url_defaults
def versionar_estaticos(endpoint, valores):
    '''
    Agrega a los links de url_for('static', ...) la fecha de modificacion del
    archivo (?v=...). Asi el navegador los puede guardar mucho tiempo: cuando el
    archivo cambia, cambia la URL y se baja el nuevo.
    '''
    if endpoint == "static" and "filename" in valores and "v" not in valores:
        ruta = os.path.join(app.static_folder, valores["filename"])
        try:
            valores["v"] = int(os.stat(ruta).st_mtime)
        except OSError:
            pass


def mapa_de_modulos():
    '''
    Import map de todos los modulos JS: "/static/js/x.js" -> "/static/js/x.js?v=...".
    Con esto tambien los modulos que se importan entre si (import ... from "./x.js")
    se piden versionados y el navegador los guarda; cuando un archivo cambia,
    cambia su version y se baja el nuevo.
    '''
    carpeta = os.path.join(app.static_folder, "js")
    imports = {}
    for raiz, _, archivos in os.walk(carpeta):
        for archivo in archivos:
            if archivo.endswith(".js"):
                ruta = os.path.join(raiz, archivo)
                url = "/static/" + os.path.relpath(ruta, app.static_folder).replace(os.sep, "/")
                imports[url] = f"{url}?v={int(os.stat(ruta).st_mtime)}"
    return {"imports": imports}


def estilos_versionados():
    '''URLs versionadas de todas las hojas de estilo (para la precarga del dashboard).'''
    urls = []
    for raiz, _, archivos in os.walk(os.path.join(app.static_folder, "css")):
        for archivo in archivos:
            if archivo.endswith(".css"):
                ruta = os.path.join(raiz, archivo)
                url = "/static/" + os.path.relpath(ruta, app.static_folder).replace(os.sep, "/")
                urls.append(f"{url}?v={int(os.stat(ruta).st_mtime)}")
    return urls


@app.context_processor
def agregar_mapa_de_modulos():
    '''
    Deja disponibles en las plantillas:
      {{ mapa_de_modulos }}: el import map (va antes de cualquier script).
      {{ estilos_versionados }}: la lista de CSS, que usa la precarga.
    '''
    return {
        "mapa_de_modulos": Markup(json.dumps(mapa_de_modulos())),
        "estilos_versionados": Markup(json.dumps(estilos_versionados())),
    }


@app.after_request
def cachear_estaticos_versionados(respuesta):
    '''
    Los estaticos pedidos con ?v=... se guardan un año en el navegador.
    Los que se piden sin version (los modulos que importa cada JS) siguen
    como antes: el navegador pregunta si cambiaron.
    '''
    if request.path.startswith("/static/") and request.args.get("v") and respuesta.status_code == 200:
        respuesta.cache_control.no_cache = None
        respuesta.cache_control.public = True
        respuesta.cache_control.max_age = UN_ANIO
        respuesta.cache_control.immutable = True
    return respuesta

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/herramientas")
def herramientas():
    return render_template("herramientas/herramientas.html")

@app.route("/consumibles")
def consumibles():
    return render_template("consumibles/consumibles.html")

@app.route("/botas")
def botas():
    return render_template("botas/botas.html")

@app.route("/movimientos")
def movimientos():
    return render_template("movimientos/movimientos.html")

@app.route("/usuarios")
def usuarios():
    return render_template("usuarios/usuarios.html")

@app.route("/obras")
def obras():
    return render_template("obras/obras.html")

@app.route("/obras/<int:obra_id>")
def detalle_obra(obra_id):
    return render_template("obras/detalle.html", obra_id=obra_id)




if __name__ == "__main__":
    import sys

    if "--debug" in sys.argv:
        # Servidor de desarrollo de Flask: se reinicia solo al editar el codigo
        app.run("127.0.0.1", port=5002, debug=True)
    else:
        # waitress mantiene abiertas las conexiones entre pedidos: el servidor de
        # desarrollo abre una por pedido, y por el reenvio de puertos de
        # Codespaces/VS Code eso hacia todo mucho mas lento.
        from waitress import serve

        print("Front en http://127.0.0.1:5002 (waitress). Para recarga automatica: python app.py --debug")
        serve(app, host="127.0.0.1", port=5002, threads=8)