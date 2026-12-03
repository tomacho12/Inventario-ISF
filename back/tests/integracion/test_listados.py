'''Los listados y detalles ejecutan su SQL real sin errores, y la paginacion cuenta bien'''
import pytest


@pytest.mark.parametrize("ruta", [
    "/herramientas/",
    "/herramientas/1",
    "/herramientas/obtenerSerie/1",
    "/obras/",
    "/obras/1",
    "/estados/",
    "/estados/1",
    "/tiposherramientas/",
    "/tiposherramientas/1",
    "/tiposconsumibles/",
    "/marca/",
    "/marca/1",
    "/usuarios/",
    "/usuarios/logueado",
    "/movimientos/",
    "/movimientos/9",
    "/movimientos/resumen",
    "/dashboard/resumenes",
    "/dashboard/previsualizacionObras",
    "/dashboard/ultimosMovimientos",
    "/consumibles/",
])
def test_get_responde_200(admin, ruta):
    respuesta = admin.get(ruta)
    assert respuesta.status_code == 200, respuesta.get_json()


def test_paginacion_de_herramientas_coincide_con_la_base(admin, consultar):
    total = consultar("SELECT COUNT(*) AS total FROM herramientas WHERE nodo_id = 1")[0]["total"]
    ultima_pagina = -(-total // 10)

    primera = admin.get("/herramientas/").get_json()
    ultima = admin.get(f"/herramientas/?pagina={ultima_pagina}").get_json()
    despues = admin.get(f"/herramientas/?pagina={ultima_pagina + 1}").get_json()

    assert primera["total_registros"] == total
    assert len(primera["datos"]) == 10
    assert len(ultima["datos"]) == total - (ultima_pagina - 1) * 10
    assert despues["datos"] == []


def test_paginas_de_herramientas_no_se_repiten(admin):
    ids = []
    pagina = 1
    while True:
        datos = admin.get(f"/herramientas/?pagina={pagina}").get_json()["datos"]
        if not datos:
            break
        ids += [herramienta["id"] for herramienta in datos]
        pagina += 1

    assert len(ids) == len(set(ids))


def test_movimientos_se_listan_y_paginan(admin, consultar):
    total = consultar(
        "SELECT COUNT(*) AS total FROM movimientos WHERE nodo_id = 1"
    )[0]["total"]

    respuesta = admin.get("/movimientos/").get_json()

    assert respuesta["total_registros"] == total
    assert respuesta["registros_por_pagina"] == 3
    # El mas reciente del nodo 1 en el seed: la devolucion de 2 herramientas al deposito
    ultimo = respuesta["datos"][0]
    assert (ultimo["motivo"], ultimo["cantidad_herramientas"], ultimo["cantidad_consumibles"]) == ("Devolución", 2, 0)
