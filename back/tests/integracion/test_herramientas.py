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
        "JOIN movimientos m ON m.id = mh.movimiento_id WHERE m.nodo_id = 1 AND m.motivo <> 'Ingreso' LIMIT 1"
    )[0]["id"]

    respuesta = admin.delete(f"/herramientas/eliminar/{con_movimientos}")

    assert respuesta.status_code == 409
    assert consultar("SELECT id FROM herramientas WHERE id = %s", (con_movimientos,))


def test_eliminar_herramienta_cargada_por_error_borra_tambien_su_ingreso(admin, consultar, base_limpia):
    creada = admin.post("/herramientas/crear", json=HERRAMIENTA).get_json()
    ingreso = consultar(
        "SELECT movimiento_id FROM movimientos_herramientas WHERE herramienta_id = %s", (creada["id"],)
    )[0]["movimiento_id"]

    respuesta = admin.delete(f"/herramientas/eliminar/{creada['id']}")

    assert respuesta.status_code == 204
    assert consultar("SELECT id FROM herramientas WHERE id = %s", (creada["id"],)) == []
    assert consultar("SELECT id FROM movimientos WHERE id = %s", (ingreso,)) == []


def test_el_alta_de_una_herramienta_registra_su_ingreso(admin, consultar, base_limpia):
    creada = admin.post("/herramientas/crear", json=HERRAMIENTA).get_json()

    ingreso = consultar("""
        SELECT m.motivo, m.ubicacion_origen, m.ubicacion_destino, m.colaborador
        FROM movimientos_herramientas mh JOIN movimientos m ON m.id = mh.movimiento_id
        WHERE mh.herramienta_id = %s
    """, (creada["id"],))
    assert ingreso == [{"motivo": "Ingreso", "ubicacion_origen": None, "ubicacion_destino": 1, "colaborador": 11}]


def test_crear_herramienta_en_obra_de_otro_nodo_responde_400(admin, consultar):
    obra_otro_nodo = consultar("SELECT id FROM obras WHERE nodo_id <> 1 LIMIT 1")[0]["id"]
    respuesta = admin.post("/herramientas/crear", json={**HERRAMIENTA, "obras_id": obra_otro_nodo})
    assert respuesta.status_code == 400
    assert respuesta.get_json() == {"error": "La obra no existe en tu nodo."}


def test_no_se_puede_cambiar_la_obra_editando_la_herramienta(admin, consultar):
    herramienta = consultar("SELECT * FROM herramientas WHERE nodo_id = 1 AND obras_id = 1 LIMIT 1")[0]
    datos = {
        "tipos_herramientas_id": herramienta["tipos_herramientas_id"], "marca_id": herramienta["marca_id"],
        "modelo": herramienta["modelo"], "serie": herramienta["serie"],
        "fecha_compra": str(herramienta["fecha_compra"]), "valor": float(herramienta["valor"]),
        "estados_id": herramienta["estados_id"], "comentarios": herramienta["comentarios"],
    }

    a_otra_obra = admin.put(f"/herramientas/actualizar/{herramienta['id']}", json={**datos, "obras_id": 2})
    misma_obra = admin.put(f"/herramientas/actualizar/{herramienta['id']}", json={**datos, "obras_id": 1})

    assert a_otra_obra.status_code == 400
    assert misma_obra.status_code == 200
    assert consultar("SELECT obras_id FROM herramientas WHERE id = %s", (herramienta["id"],))[0]["obras_id"] == 1


@pytest.mark.parametrize("id_inexistente", [9999])
def test_eliminar_herramienta_inexistente_responde_404(admin, id_inexistente):
    assert admin.delete(f"/herramientas/eliminar/{id_inexistente}").status_code == 404
