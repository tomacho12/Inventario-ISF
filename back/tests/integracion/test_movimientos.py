'''Registrar movimientos (traslado de herramientas y consumibles) contra la base real'''

ORIGEN = 1   # Deposito Central, nodo 1
DESTINO = 2  # Obra Hospital, nodo 1


def herramientas_en_obra(consultar, obra, cantidad):
    filas = consultar(
        "SELECT id FROM herramientas WHERE obras_id = %s AND nodo_id = 1 ORDER BY id LIMIT %s",
        (obra, cantidad)
    )
    return [fila["id"] for fila in filas]


def movimiento(ids, origen=ORIGEN, destino=DESTINO, consumibles=()):
    '''Cuerpo de POST /movimientos/; consumibles es una lista de (id, cantidad)'''
    return {
        "ubicacion_origen": origen,
        "ubicacion_destino": destino,
        "motivo": "Traslado",
        "comentario": "test de integracion",
        "elementos": [{"tipo": "herramienta", "id": id_herramienta} for id_herramienta in ids]
                     + [{"tipo": "consumible", "id": id_c, "cantidad": cant} for id_c, cant in consumibles],
    }


def test_registrar_movimiento_mueve_las_herramientas(admin, consultar, base_limpia):
    ids = herramientas_en_obra(consultar, ORIGEN, 2)

    respuesta = admin.post("/movimientos/", json=movimiento(ids))

    assert respuesta.status_code == 201, respuesta.get_json()
    numero = respuesta.get_json()["id"]

    guardado = consultar("SELECT * FROM movimientos WHERE id = %s", (numero,))[0]
    assert (guardado["ubicacion_origen"], guardado["ubicacion_destino"], guardado["colaborador"]) == (ORIGEN, DESTINO, 11)
    filas = consultar("SELECT herramienta_id FROM movimientos_herramientas WHERE movimiento_id = %s", (numero,))
    assert sorted(f["herramienta_id"] for f in filas) == ids

    ubicaciones = consultar(
        f"SELECT obras_id FROM herramientas WHERE id IN ({', '.join(['%s'] * len(ids))})", ids
    )
    assert {u["obras_id"] for u in ubicaciones} == {DESTINO}


def test_el_movimiento_nuevo_aparece_en_el_listado(admin, consultar, base_limpia):
    ids = herramientas_en_obra(consultar, ORIGEN, 3)
    numero = admin.post("/movimientos/", json=movimiento(ids)).get_json()["id"]

    detalle = admin.get(f"/movimientos/{numero}").get_json()

    assert sorted(h["id"] for h in detalle["herramientas"]) == ids
    assert detalle["consumibles"] == []


def test_herramienta_que_no_esta_en_el_origen_no_mueve_nada(admin, consultar):
    en_origen = herramientas_en_obra(consultar, ORIGEN, 1)
    en_otra_obra = herramientas_en_obra(consultar, DESTINO, 1)
    movimientos_antes = consultar("SELECT COUNT(*) AS total FROM movimientos")[0]["total"]

    respuesta = admin.post("/movimientos/", json=movimiento(en_origen + en_otra_obra))

    assert respuesta.status_code == 400
    assert consultar("SELECT COUNT(*) AS total FROM movimientos")[0]["total"] == movimientos_antes
    assert consultar("SELECT obras_id FROM herramientas WHERE id = %s", en_origen)[0]["obras_id"] == ORIGEN


def test_no_se_puede_mover_a_una_obra_de_otro_nodo(admin, consultar):
    obra_otro_nodo = consultar("SELECT id FROM obras WHERE nodo_id <> 1 LIMIT 1")[0]["id"]
    ids = herramientas_en_obra(consultar, ORIGEN, 1)

    respuesta = admin.post("/movimientos/", json=movimiento(ids, destino=obra_otro_nodo))

    assert respuesta.status_code == 400


# Resumen del mes (panel derecho de la pagina Movimientos)

def test_resumen_solo_cuenta_el_mes_actual(admin, consultar):
    # Los movimientos del seed son de meses anteriores
    del_mes = consultar("""
        SELECT COUNT(*) AS total FROM movimientos
        WHERE nodo_id = 1 AND YEAR(fecha) = YEAR(CURRENT_DATE()) AND MONTH(fecha) = MONTH(CURRENT_DATE())
    """)[0]["total"]
    assert del_mes == 0

    resumen = admin.get("/movimientos/resumen").get_json()

    assert resumen == {"total_mes": 0, "total_herramientas": 0, "total_obras": 0}


def test_resumen_cuenta_el_movimiento_registrado_hoy(admin, consultar, base_limpia):
    ids = herramientas_en_obra(consultar, ORIGEN, 2)
    admin.post("/movimientos/", json=movimiento(ids))

    resumen = admin.get("/movimientos/resumen").get_json()

    assert resumen == {"total_mes": 1, "total_herramientas": 2, "total_obras": 2}


def test_detalle_de_movimiento_de_otro_nodo_responde_404(admin, consultar):
    de_otro_nodo = consultar("SELECT id FROM movimientos WHERE nodo_id <> 1 LIMIT 1")[0]["id"]
    assert admin.get(f"/movimientos/{de_otro_nodo}").status_code == 404


# Consumibles en un movimiento

def stock(consultar, consumible_id):
    return consultar("SELECT cantidad FROM consumibles WHERE id = %s", (consumible_id,))[0]["cantidad"]


def botas_en(consultar, obra, talle):
    return consultar("""
        SELECT c.id, c.cantidad FROM consumibles c
        JOIN elementos_proteccion ep ON ep.consumible_id = c.id
        WHERE c.nodo_id = 1 AND c.obras_id = %s AND c.nombre = 'Bota de seguridad'
          AND c.modelo = 'Francés' AND ep.talle = %s
    """, (obra, talle))


def test_mover_botas_crea_el_stock_en_el_destino(admin, consultar, base_limpia):
    # Seed: 5 pares Ombu Frances talle 40 en el Deposito Central (id 23), ninguno en la Obra Hospital
    assert botas_en(consultar, DESTINO, "40") == []

    respuesta = admin.post("/movimientos/", json=movimiento([], consumibles=[(23, 3)]))

    assert respuesta.status_code == 201, respuesta.get_json()
    assert stock(consultar, 23) == 2
    en_destino = botas_en(consultar, DESTINO, "40")
    assert [fila["cantidad"] for fila in en_destino] == [3]
    numero = respuesta.get_json()["id"]
    assert consultar("SELECT consumible_id, cantidad FROM movimientos_consumibles WHERE movimiento_id = %s", (numero,)) == [
        {"consumible_id": 23, "cantidad": 3}
    ]


def test_mover_dos_veces_suma_en_la_misma_fila_del_destino(admin, consultar, base_limpia):
    admin.post("/movimientos/", json=movimiento([], consumibles=[(23, 2)]))
    admin.post("/movimientos/", json=movimiento([], consumibles=[(23, 1)]))

    assert stock(consultar, 23) == 2
    assert [fila["cantidad"] for fila in botas_en(consultar, DESTINO, "40")] == [3]


def test_mover_herramientas_y_consumibles_juntos(admin, consultar, base_limpia):
    ids = herramientas_en_obra(consultar, ORIGEN, 2)

    respuesta = admin.post("/movimientos/", json=movimiento(ids, consumibles=[(23, 1), (4, 50)]))

    assert respuesta.status_code == 201, respuesta.get_json()
    numero = respuesta.get_json()["id"]
    detalle = admin.get(f"/movimientos/{numero}").get_json()
    assert sorted(h["id"] for h in detalle["herramientas"]) == ids
    assert sorted((c["id"], c["cantidad"]) for c in detalle["consumibles"]) == [(4, 50), (23, 1)]
    listado = admin.get("/movimientos/").get_json()["datos"]
    nuevo = next(m for m in listado if m["id"] == numero)
    assert (nuevo["cantidad_herramientas"], nuevo["cantidad_consumibles"]) == (2, 2)


def test_sin_stock_suficiente_responde_400_y_no_cambia_nada(admin, consultar):
    herramienta = herramientas_en_obra(consultar, ORIGEN, 1)
    movimientos_antes = consultar("SELECT COUNT(*) AS total FROM movimientos")[0]["total"]

    respuesta = admin.post("/movimientos/", json=movimiento(herramienta, consumibles=[(23, 99)]))

    assert respuesta.status_code == 400
    assert "stock suficiente" in respuesta.get_json()["error"]
    assert stock(consultar, 23) == 5
    assert consultar("SELECT COUNT(*) AS total FROM movimientos")[0]["total"] == movimientos_antes
    assert consultar("SELECT obras_id FROM herramientas WHERE id = %s", herramienta)[0]["obras_id"] == ORIGEN


def test_consumible_que_no_esta_en_el_origen_responde_400(admin, consultar):
    # El consumible 25 (botas talle 42) esta en la Obra Hospital, no en el Deposito Central
    respuesta = admin.post("/movimientos/", json=movimiento([], consumibles=[(25, 1)]))
    assert respuesta.status_code == 400
    assert stock(consultar, 25) == 10
