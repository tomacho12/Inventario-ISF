"""Ninguna ruta de la API responde sin sesión, salvo ingresar y salir."""
import re

from app import app

PUBLICAS = {"login.ingresar", "login.salir", "static"}


def test_todas_las_rutas_piden_sesion():
    cliente = app.test_client()
    for regla in app.url_map.iter_rules():
        if regla.endpoint in PUBLICAS:
            continue
        url = re.sub(r"<[^>]+>", "1", regla.rule)
        for metodo in regla.methods - {"HEAD", "OPTIONS"}:
            respuesta = cliente.open(url, method=metodo)
            assert respuesta.status_code == 401, f"{metodo} {url} no pide sesión"
