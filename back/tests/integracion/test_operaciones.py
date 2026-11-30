'''Registrar una operacion (traslado de varias herramientas) contra la base real'''

ORIGEN = 1   # Deposito Central, nodo 1
DESTINO = 2  # Obra Hospital, nodo 1


def herramientas_en_obra(consultar, obra, cantidad):
    filas = consultar(
        "SELECT id FROM herramientas WHERE obras_id = %s AND nodo_id = 1 ORDER BY id LIMIT %s",
        (obra, cantidad)
    )
    return [fila["id"] for fila in filas]


def operacion(ids, origen=ORIGEN, destino=DESTINO):
    return {
        "ubicacion_origen": origen,
        "ubicacion_destino": destino,
        "motivo": "Traslado",
        "comentario": "test de integracion",
        "elementos": [{"tipo": "herramienta", "id": id_herramienta} for id_herramienta in ids],
    }


def test_registrar_operacion_mueve_las_herramientas(admin, consultar, base_limpia):
    ids = herramientas_en_obra(consultar, ORIGEN, 2)

    respuesta = admin.post("/movimientos/operaciones", json=operacion(ids))

    assert respuesta.status_code == 201, respuesta.get_json()
    numero = respuesta.get_json()["operacion"]

    movimientos = consultar("SELECT * FROM movimientos WHERE operacion = %s", (numero,))
    assert sorted(m["herramientas_id"] for m in movimientos) == ids
    assert all(m["ubicacion_destino"] == DESTINO and m["colaborador"] == 11 for m in movimientos)

    ubicaciones = consultar(
        f"SELECT obras_id FROM herramientas WHERE id IN ({', '.join(['%s'] * len(ids))})", ids
    )
    assert {u["obras_id"] for u in ubicaciones} == {DESTINO}


def test_la_operacion_nueva_aparece_en_el_listado(admin, consultar, base_limpia):
    ids = herramientas_en_obra(consultar, ORIGEN, 3)
    numero = admin.post("/movimientos/operaciones", json=operacion(ids)).get_json()["operacion"]

    detalle = admin.get(f"/movimientos/operaciones/{numero}").get_json()

    assert sorted(h["id"] for h in detalle) == ids


def test_herramienta_que_no_esta_en_el_origen_no_mueve_nada(admin, consultar):
    en_origen = herramientas_en_obra(consultar, ORIGEN, 1)
    en_otra_obra = herramientas_en_obra(consultar, DESTINO, 1)
    movimientos_antes = consultar("SELECT COUNT(*) AS total FROM movimientos")[0]["total"]

    respuesta = admin.post("/movimientos/operaciones", json=operacion(en_origen + en_otra_obra))

    assert respuesta.status_code == 400
    assert consultar("SELECT COUNT(*) AS total FROM movimientos")[0]["total"] == movimientos_antes
    assert consultar("SELECT obras_id FROM herramientas WHERE id = %s", en_origen)[0]["obras_id"] == ORIGEN


def test_no_se_puede_mover_a_una_obra_de_otro_nodo(admin, consultar):
    obra_otro_nodo = consultar("SELECT id FROM obras WHERE nodo_id <> 1 LIMIT 1")[0]["id"]
    ids = herramientas_en_obra(consultar, ORIGEN, 1)

    respuesta = admin.post("/movimientos/operaciones", json=operacion(ids, destino=obra_otro_nodo))

    assert respuesta.status_code == 400


# Resumen del mes (panel derecho de la pagina Movimientos)

def test_resumen_solo_cuenta_el_mes_actual(admin, consultar):
    # Las operaciones del seed son de meses anteriores
    del_mes = consultar("""
        SELECT COUNT(*) AS total FROM movimientos
        WHERE nodo_id = 1 AND YEAR(fecha) = YEAR(CURRENT_DATE()) AND MONTH(fecha) = MONTH(CURRENT_DATE())
    """)[0]["total"]
    assert del_mes == 0

    resumen = admin.get("/movimientos/operaciones/resumen").get_json()

    assert resumen == {"total_mes": 0, "total_herramientas": 0, "total_obras": 0}


def test_resumen_cuenta_la_operacion_registrada_hoy(admin, consultar, base_limpia):
    ids = herramientas_en_obra(consultar, ORIGEN, 2)
    admin.post("/movimientos/operaciones", json=operacion(ids))

    resumen = admin.get("/movimientos/operaciones/resumen").get_json()

    assert resumen == {"total_mes": 1, "total_herramientas": 2, "total_obras": 2}
