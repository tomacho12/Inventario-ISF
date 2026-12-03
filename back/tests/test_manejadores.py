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


# Errores de MySQL que las rutas no atrapan (manejador global error_mysql)

def test_error_mysql_desconocido_responde_500(logueado, base):
    from mysql.connector.errors import ProgrammingError
    base(error=ProgrammingError(msg="Unknown column 'x' in 'field list'", errno=1054))
    respuesta = logueado.get("/obras/")
    assert respuesta.status_code == 500
    assert respuesta.get_json() == {"error": "Server error"}


def test_error_de_clave_foranea_en_cualquier_ruta_responde_400(logueado, base):
    from errores_mysql import ERROR_CLAVE_FORANEA
    base(error=ERROR_CLAVE_FORANEA)
    respuesta = logueado.post("/estados/crear", json={"estado": "Nuevo"})
    assert respuesta.status_code == 400
    assert respuesta.get_json() == {"error": "No existe el valor indicado en obras_id"}


# conexion_base()

def test_conexion_base_hace_rollback_y_cierra_si_algo_falla(monkeypatch):
    import pytest

    class ConexionFalsa:
        rollbacks = 0

        def rollback(self):
            self.rollbacks += 1

    conexion_falsa, cursor_falso = ConexionFalsa(), object()
    cerradas = []
    monkeypatch.setattr(conexion, "abrir_conexion", lambda: (conexion_falsa, cursor_falso))
    monkeypatch.setattr(conexion, "cerrar_conexion", lambda c, cur: cerradas.append(c))

    with pytest.raises(RuntimeError):
        with conexion.conexion_base():
            raise RuntimeError("falla en medio de la ruta")

    assert conexion_falsa.rollbacks == 1
    assert cerradas == [conexion_falsa]
