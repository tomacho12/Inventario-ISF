'''Alta y baja de obras contra la base real'''
import pytest

OBRA = {"nombre": "Obra de prueba", "ubicacion": "CABA", "fecha_inicio": None, "fecha_fin": None}


@pytest.mark.xfail(
    strict=True,
    reason="Error conocido: obras.crear no manda nodo_id, que es obligatorio en la "
           "tabla (MySQL responde 1364 y la ruta 500). Hay que tomar el nodo del "
           "usuario logueado; al arreglarlo, quitar este xfail.",
)
def test_crear_obra(admin, consultar, base_limpia):
    respuesta = admin.post("/obras/crear", json=OBRA)

    assert respuesta.status_code == 200, respuesta.get_json()
    assert consultar("SELECT id FROM obras WHERE nombre = %s", (OBRA["nombre"],))


def test_eliminar_obra_con_herramientas_responde_409(admin, consultar):
    obra_en_uso = consultar(
        "SELECT DISTINCT obras_id AS id FROM herramientas WHERE obras_id IS NOT NULL LIMIT 1"
    )[0]["id"]

    respuesta = admin.delete(f"/obras/eliminar/{obra_en_uso}")

    assert respuesta.status_code == 409
    assert consultar("SELECT id FROM obras WHERE id = %s", (obra_en_uso,))
