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
