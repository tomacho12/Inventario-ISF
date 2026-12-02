'''Alta y baja de herramientas contra la base real (claves foraneas, duplicados, en uso)'''
import pytest

HERRAMIENTA = {
    "tipos_herramientas_id": 1,
    "marca_id": 1,
    "modelo": "GSB 13 RE",
    "serie": "TEST-INT-001",
    "fecha_compra": "2026-01-15",
    "valor": 180000,
    "estados_id": 1,
    "obras_id": 1,
    "comentarios": "creada por un test de integracion",
}


def test_crear_herramienta_la_guarda_en_el_nodo_del_usuario(admin, consultar, base_limpia):
    respuesta = admin.post("/herramientas/crear", json=HERRAMIENTA)

    assert respuesta.status_code == 200, respuesta.get_json()
    guardada = consultar("SELECT * FROM herramientas WHERE serie = %s", (HERRAMIENTA["serie"],))
    assert len(guardada) == 1
    assert guardada[0]["nodo_id"] == 1
    assert respuesta.get_json()["serie"] == HERRAMIENTA["serie"]


def test_crear_herramienta_con_obra_inexistente_responde_400(admin, consultar):
    respuesta = admin.post("/herramientas/crear", json={**HERRAMIENTA, "obras_id": 9999})

    assert respuesta.status_code == 400
    assert "obra" in respuesta.get_json()["error"].lower()
    assert consultar("SELECT id FROM herramientas WHERE serie = %s", (HERRAMIENTA["serie"],)) == []


def test_crear_herramienta_con_serie_repetida_responde_400(admin, consultar):
    serie_existente = consultar("SELECT serie FROM herramientas LIMIT 1")[0]["serie"]

    respuesta = admin.post("/herramientas/crear", json={**HERRAMIENTA, "serie": serie_existente})

    assert respuesta.status_code == 400
    assert serie_existente in respuesta.get_json()["error"]


def test_eliminar_herramienta_con_movimientos_responde_409(admin, consultar):
    con_movimientos = consultar(
        "SELECT DISTINCT mh.herramienta_id AS id FROM movimientos_herramientas mh "
        "JOIN movimientos m ON m.id = mh.movimiento_id WHERE m.nodo_id = 1 LIMIT 1"
    )[0]["id"]

    respuesta = admin.delete(f"/herramientas/eliminar/{con_movimientos}")

    assert respuesta.status_code == 409
    assert consultar("SELECT id FROM herramientas WHERE id = %s", (con_movimientos,))


def test_eliminar_herramienta_sin_movimientos(admin, consultar, base_limpia):
    sin_movimientos = consultar("""
        SELECT h.id FROM herramientas h
        LEFT JOIN movimientos_herramientas m ON m.herramienta_id = h.id
        WHERE h.nodo_id = 1 AND m.id IS NULL
        LIMIT 1
    """)[0]["id"]

    respuesta = admin.delete(f"/herramientas/eliminar/{sin_movimientos}")

    assert respuesta.status_code == 204
    assert consultar("SELECT id FROM herramientas WHERE id = %s", (sin_movimientos,)) == []


@pytest.mark.parametrize("id_inexistente", [9999])
def test_eliminar_herramienta_inexistente_responde_404(admin, id_inexistente):
    assert admin.delete(f"/herramientas/eliminar/{id_inexistente}").status_code == 404
