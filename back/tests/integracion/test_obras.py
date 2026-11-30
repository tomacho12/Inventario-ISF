'''Alta y baja de obras contra la base real'''

OBRA = {"nombre": "Obra de prueba", "ubicacion": "CABA", "fecha_inicio": None, "fecha_fin": None}


def test_crear_obra_la_guarda_en_el_nodo_del_usuario(admin, consultar, base_limpia):
    respuesta = admin.post("/obras/crear", json=OBRA)

    assert respuesta.status_code == 200, respuesta.get_json()
    assert respuesta.get_json()["nombre"] == OBRA["nombre"]
    guardada = consultar("SELECT nodo_id FROM obras WHERE nombre = %s", (OBRA["nombre"],))
    assert [fila["nodo_id"] for fila in guardada] == [1]


def test_listado_solo_trae_obras_del_nodo(admin, consultar):
    del_nodo = {fila["id"] for fila in consultar("SELECT id FROM obras WHERE nodo_id = 1")}

    obras = admin.get("/obras/").get_json()

    assert {obra["id"] for obra in obras} == del_nodo


def test_usuario_estandar_no_ve_ni_borra_obras_de_otro_nodo(estandar, consultar):
    de_otro_nodo = consultar("SELECT id FROM obras WHERE nodo_id <> 1 LIMIT 1")[0]["id"]

    assert estandar.get(f"/obras/{de_otro_nodo}").status_code == 404
    assert estandar.delete(f"/obras/eliminar/{de_otro_nodo}").status_code == 404
    assert consultar("SELECT id FROM obras WHERE id = %s", (de_otro_nodo,))


def test_admin_ve_obras_de_otro_nodo(admin, consultar):
    de_otro_nodo = consultar("SELECT id FROM obras WHERE nodo_id <> 1 LIMIT 1")[0]["id"]
    assert admin.get(f"/obras/{de_otro_nodo}").status_code == 200


def test_eliminar_obra_con_herramientas_responde_409(admin, consultar):
    obra_en_uso = consultar(
        "SELECT DISTINCT obras_id AS id FROM herramientas WHERE obras_id IS NOT NULL LIMIT 1"
    )[0]["id"]

    respuesta = admin.delete(f"/obras/eliminar/{obra_en_uso}")

    assert respuesta.status_code == 409
    assert consultar("SELECT id FROM obras WHERE id = %s", (obra_en_uso,))
