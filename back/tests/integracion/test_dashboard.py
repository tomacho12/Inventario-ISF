'''Datos del dashboard contra la base real'''
from email.utils import parsedate_to_datetime

from test_operaciones import ORIGEN, DESTINO, herramientas_en_obra, operacion


def test_ultimos_movimientos_muestra_el_tipo_real_de_cada_herramienta(admin, consultar, base_limpia):
    ids = herramientas_en_obra(consultar, ORIGEN, 1)
    tipo_real = consultar("""
        SELECT th.tipos FROM herramientas h
        JOIN tipos_herramientas th ON th.id = h.tipos_herramientas_id
        WHERE h.id = %s
    """, ids)[0]["tipos"]
    nombres = {fila["id"]: fila["nombre"] for fila in consultar("SELECT id, nombre FROM obras")}

    admin.post("/movimientos/operaciones", json=operacion(ids))
    ultimo = admin.get("/dashboard/ultimosMovimientos").get_json()[0]

    assert ultimo["herramientas"] == tipo_real
    assert ultimo["ubicacion_origen"] == nombres[ORIGEN]
    assert ultimo["ubicacion_destino"] == nombres[DESTINO]


def test_ultimos_movimientos_del_mas_reciente_al_mas_viejo(admin):
    ultimos = admin.get("/dashboard/ultimosMovimientos").get_json()
    fechas = [movimiento["fecha"] for movimiento in ultimos]

    assert len(ultimos) == 5
    # Flask devuelve las fechas como texto (ej. "Thu, 24 Sep 2026 00:00:00 GMT")
    assert fechas == sorted(fechas, key=parsedate_to_datetime, reverse=True)


def test_ultimos_movimientos_incluye_devoluciones_sin_destino(admin, consultar):
    # La operacion mas reciente del nodo 1 en el seed es una devolucion (sin destino)
    mas_reciente = consultar("""
        SELECT ubicacion_destino FROM movimientos WHERE nodo_id = 1
        ORDER BY fecha DESC, id DESC LIMIT 1
    """)[0]
    assert mas_reciente["ubicacion_destino"] is None

    ultimo = admin.get("/dashboard/ultimosMovimientos").get_json()[0]

    assert ultimo["ubicacion_destino"] is None
