'''CRUD de los catalogos (estados, tipos de herramientas, marca) contra la base real'''
import pytest

CATALOGOS = [
    ("/estados", "estado"),
    ("/tiposherramientas", "tipos"),
    ("/marca", "nombre"),
]


@pytest.mark.parametrize("ruta,campo", CATALOGOS)
def test_listado_trae_id_y_campo(admin, ruta, campo):
    datos = admin.get(f"{ruta}/").get_json()
    assert datos and set(datos[0]) == {"id", campo}


@pytest.mark.parametrize("ruta,campo", CATALOGOS)
def test_crear_y_actualizar(admin, base_limpia, ruta, campo):
    creado = admin.post(f"{ruta}/crear", json={campo: "Valor de prueba"})
    assert creado.status_code == 200, creado.get_json()
    id_creado = creado.get_json()["id"]

    actualizado = admin.put(f"{ruta}/actualizar/{id_creado}", json={campo: "Valor cambiado"})

    assert actualizado.get_json() == {"id": id_creado, campo: "Valor cambiado"}
    assert admin.get(f"{ruta}/{id_creado}").get_json()[campo] == "Valor cambiado"


@pytest.mark.parametrize("ruta,campo", CATALOGOS)
def test_valor_repetido_responde_400(admin, ruta, campo):
    existente = admin.get(f"{ruta}/").get_json()[0][campo]

    respuesta = admin.post(f"{ruta}/crear", json={campo: existente})

    assert respuesta.status_code == 400
    assert existente in respuesta.get_json()["error"]


@pytest.mark.parametrize("ruta,campo", CATALOGOS)
def test_inexistente_responde_404(admin, ruta, campo):
    assert admin.get(f"{ruta}/9999").status_code == 404
    assert admin.put(f"{ruta}/actualizar/9999", json={campo: "x"}).status_code == 404


def test_eliminar_estado_en_uso_responde_409(admin, consultar):
    en_uso = consultar("SELECT DISTINCT estados_id AS id FROM herramientas WHERE estados_id IS NOT NULL LIMIT 1")[0]["id"]
    assert admin.delete(f"/estados/eliminar/{en_uso}").status_code == 409


def test_eliminar_estado_sin_uso(admin, consultar, base_limpia):
    id_creado = admin.post("/estados/crear", json={"estado": "Temporal"}).get_json()["id"]

    assert admin.delete(f"/estados/eliminar/{id_creado}").status_code == 204
    assert consultar("SELECT id FROM estados WHERE id = %s", (id_creado,)) == []


def test_marca_no_tiene_ruta_de_borrado(admin):
    assert admin.delete("/marca/eliminar/1").status_code == 404
