'''Tests de los manejadores de errores globales (registrar_manejadores en errores.py)'''
import conexion


def test_ruta_inexistente_responde_404_en_json(cliente):
    respuesta = cliente.get("/ruta-que-no-existe")
    assert respuesta.status_code == 404
    assert respuesta.get_json() == {"error": "Ruta no encontrada"}


def test_metodo_no_permitido_responde_405_en_json(cliente):
    respuesta = cliente.delete("/obras/")
    assert respuesta.status_code == 405
    assert respuesta.get_json() == {"error": "Método no permitido"}


def test_base_caida_responde_503(logueado, monkeypatch):
    # Usa el abrir_conexion real, simulando que MySQL no responde
    monkeypatch.setattr(conexion, "conectar_deb", lambda: None)
    respuesta = logueado.get("/obras/")
    assert respuesta.status_code == 503
    assert respuesta.get_json() == {"error": "La base de datos no está disponible"}


def test_error_inesperado_responde_500_en_json(logueado, base):
    base(error=RuntimeError("algo que ninguna ruta atrapa"))
    respuesta = logueado.get("/obras/")
    assert respuesta.status_code == 500
    assert respuesta.get_json() == {"error": "Server error"}
