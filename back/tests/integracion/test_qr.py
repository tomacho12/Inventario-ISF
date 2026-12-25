'''Codigos QR contra la base real'''
import io
import zipfile


def test_exportar_y_buscar_por_codigo(estandar):
    respuesta = estandar.get("/qr/exportar")
    assert respuesta.status_code == 200
    nombres = zipfile.ZipFile(io.BytesIO(respuesta.data)).namelist()
    assert "indice.csv" in nombres

    codigo = next(n for n in nombres if n.startswith("ISF-H-"))[:-4]
    assert estandar.get(f"/qr/{codigo}").get_json()["tipo"] == "herramienta"
    assert estandar.get("/qr/no-existe").status_code == 404


def test_el_consumible_conserva_su_codigo_al_moverse(estandar, consultar, base_limpia):
    fila = consultar("SELECT id, codigo FROM consumibles "
                     "WHERE obras_id = 1 AND nodo_id = 1 AND cantidad > 0 LIMIT 1")[0]

    respuesta = estandar.post("/movimientos/", json={
        "ubicacion_origen": 1, "ubicacion_destino": 2, "motivo": "Traslado",
        "elementos": [{"tipo": "consumible", "id": fila["id"], "cantidad": 1}],
    })
    assert respuesta.status_code == 201

    obras = {f["obras_id"] for f in estandar.get(f"/qr/{fila['codigo']}").get_json()["stock"]}
    assert 2 in obras


def test_qr_exige_sesion(cliente):
    assert cliente.get("/qr/exportar").status_code == 401
    assert cliente.get("/qr/ISF-H-00000000").status_code == 401


def herramientas_del_deposito(consultar):
    filas = consultar("SELECT id FROM herramientas WHERE obras_id = 1 AND nodo_id = 1 ORDER BY id LIMIT 2")
    return [f["id"] for f in filas]


def movimiento(ids, **extra):
    return {"ubicacion_origen": 1, "ubicacion_destino": 2, "motivo": "Traslado",
            "elementos": [{"tipo": "herramienta", "id": i} for i in ids], **extra}


def test_una_rota_viaja_y_otra_se_da_de_baja(estandar, consultar, base_limpia):
    viaja, baja = herramientas_del_deposito(consultar)

    respuesta = estandar.post("/movimientos/", json=movimiento([viaja, baja], rotas=[viaja], rotas_baja=[baja]))
    assert respuesta.status_code == 201

    filas = consultar("SELECT h.id, h.obras_id, e.estado FROM herramientas h "
                      "JOIN estados e ON e.id = h.estados_id WHERE h.id IN (%s, %s)", (viaja, baja))
    estado = {f["id"]: (f["obras_id"], f["estado"]) for f in filas}
    assert estado[viaja] == (2, "Rota")
    assert estado[baja] == (None, "Rota")


def test_rota_que_no_viaja_en_el_movimiento(estandar, consultar):
    una, otra = herramientas_del_deposito(consultar)
    respuesta = estandar.post("/movimientos/", json=movimiento([una], rotas=[otra]))
    assert respuesta.status_code == 400
