'''Tests de como responden las rutas ante los distintos errores'''
import pytest
from errores_mysql import ERROR_CLAVE_FORANEA, ERROR_DUPLICADO, ERROR_EN_USO

HERRAMIENTA = {
    "tipos_herramientas_id": 1,
    "marca_id": 1,
    "modelo": "GSB13RE",
    "serie": "TAL-001",
    "fecha_compra": "2025-01-15",
    "valor": 180000,
    "estados_id": 1,
    "obras_id": 99,
    "comentarios": ""
}

OBRA = {"nombre": "Obra test", "ubicacion": "CABA", "fecha_inicio": None, "fecha_fin": None}


# Obtener / actualizar / eliminar por id

def test_obras_sin_login_responde_401(cliente, base):
    base()
    assert cliente.get("/obras/").status_code == 401
    assert cliente.post("/obras/crear", json=OBRA).status_code == 401


def test_crear_obra_la_guarda_en_el_nodo_del_usuario(logueado, base):
    cursor = base(resultado={"id": 1, **OBRA})
    respuesta = logueado.post("/obras/crear", json=OBRA)
    assert respuesta.status_code == 200
    consulta, parametros = cursor.consultas[0]
    assert "nodo_id" in consulta
    assert parametros[-1] == 1


def test_obtener_obra_existente(logueado, base):
    base(resultado={"id": 1, "nombre": "Obra test"})
    respuesta = logueado.get("/obras/1")
    assert respuesta.status_code == 200
    assert respuesta.get_json()["nombre"] == "Obra test"


def test_obtener_obra_inexistente_responde_404(logueado, base):
    base(resultado=None)
    respuesta = logueado.get("/obras/99")
    assert respuesta.status_code == 404
    assert respuesta.get_json() == {"error": "Request not found"}


def test_actualizar_obra_inexistente_responde_404(logueado, base):
    base(resultado=None)
    respuesta = logueado.put("/obras/actualizar/99", json=OBRA)
    assert respuesta.status_code == 404


def test_eliminar_obra_inexistente_responde_404(logueado, base):
    base(rowcount=0)
    respuesta = logueado.delete("/obras/eliminar/99")
    assert respuesta.status_code == 404


def test_eliminar_obra_en_uso_responde_409(logueado, base):
    base(error=ERROR_EN_USO)
    respuesta = logueado.delete("/obras/eliminar/1")
    assert respuesta.status_code == 409
    assert respuesta.get_json() == {
        "error": "No se puede eliminar porque tiene registros asociados en la tabla herramientas"
    }


def test_eliminar_herramienta_en_uso_responde_409(logueado, base):
    base(error=ERROR_EN_USO)
    respuesta = logueado.delete("/herramientas/eliminar/1")
    assert respuesta.status_code == 409


# Crear herramienta

def test_crear_herramienta_sin_login_responde_401(cliente, base):
    base()
    respuesta = cliente.post("/herramientas/crear", json=HERRAMIENTA)
    assert respuesta.status_code == 401


def test_crear_herramienta_con_obra_inexistente_responde_400(logueado, base):
    base(error=ERROR_CLAVE_FORANEA)
    respuesta = logueado.post("/herramientas/crear", json=HERRAMIENTA)
    assert respuesta.status_code == 400
    assert respuesta.get_json() == {"error": "No existe el valor indicado en obras_id"}


def test_crear_herramienta_con_serie_repetida_responde_400(logueado, base):
    base(error=ERROR_DUPLICADO)
    respuesta = logueado.post("/herramientas/crear", json=HERRAMIENTA)
    assert respuesta.status_code == 400
    assert respuesta.get_json() == {"error": "El valor TAL-001 ya existe"}


def test_crear_herramienta_con_marca_como_texto_responde_400(logueado, base):
    base()
    respuesta = logueado.post("/herramientas/crear", json={**HERRAMIENTA, "marca_id": "Bosch"})
    assert respuesta.status_code == 400
    assert respuesta.get_json() == {"error": "Tipo de datos incorrecto"}


def test_crear_herramienta_sin_campos_responde_400(logueado, base):
    base()
    respuesta = logueado.post("/herramientas/crear", json={"modelo": "GSB13RE"})
    assert respuesta.status_code == 400
    assert "error" in respuesta.get_json()


# Login

def test_login_sin_password_responde_400(cliente, base):
    base()
    respuesta = cliente.post("/", json={"email": "test@isf.org"})
    assert respuesta.status_code == 400
    assert respuesta.get_json() == {"error": "Missing field: password"}


def test_login_con_email_inexistente_responde_401(cliente, base):
    base(resultado=None)
    respuesta = cliente.post("/", json={"email": "nadie@isf.org", "password": "1234"})
    assert respuesta.status_code == 401
    assert respuesta.get_json() == {"error": "Email o Contraseña incorrectos."}


# Listar consumibles

def test_listar_consumibles_sin_login_responde_401(cliente, base):
    base()
    respuesta = cliente.get("/consumibles/")
    assert respuesta.status_code == 401


def test_listar_consumibles_sin_filtros_solo_filtra_por_nodo(logueado, base):
    cursor = base(resultado=[])
    respuesta = logueado.get("/consumibles/")
    assert respuesta.status_code == 200
    assert respuesta.get_json() == {
        "datos": [], "total_registros": 0, "pagina": 1, "registros_por_pagina": 10
    }
    consulta, parametros = cursor.consultas[0]
    assert parametros == [1]
    assert "c.cantidad > 0" not in consulta


def test_listar_consumibles_aplica_los_filtros(logueado, base):
    cursor = base(resultado=[])
    respuesta = logueado.get(
        "/consumibles/?tipo=18&obra=2&con_stock=true&talle=42&buscar=ombu&pagina=3"
    )
    assert respuesta.status_code == 200
    consulta, parametros = cursor.consultas[1]
    assert parametros == [1, 18, 2, "42", "%ombu%", "%ombu%", "%ombu%", 10, 20]
    assert "c.cantidad > 0" in consulta


@pytest.mark.parametrize("query", ["tipo=abc", "tipo=0", "obra=-1", "con_stock=si", "talle=12345678901"])
def test_listar_consumibles_con_filtro_invalido_responde_400(logueado, base, query):
    base(resultado=[])
    respuesta = logueado.get(f"/consumibles/?{query}")
    assert respuesta.status_code == 400


# Paginacion de los listados

@pytest.mark.parametrize("ruta", ["/herramientas/", "/consumibles/", "/movimientos/"])
@pytest.mark.parametrize("pagina", ["abc", "0", "-1"])
def test_listado_con_pagina_invalida_responde_400(logueado, base, ruta, pagina):
    base(resultado=[])
    respuesta = logueado.get(f"{ruta}?pagina={pagina}")
    assert respuesta.status_code == 400


@pytest.mark.parametrize("ruta,por_pagina", [
    ("/herramientas/", 10),
    ("/consumibles/", 10),
    ("/movimientos/", 3),
])
def test_listado_devuelve_la_pagina_pedida_y_el_total(logueado, base, ruta, por_pagina):
    cursor = base(resultado=[{"id": 1}], total=25)
    respuesta = logueado.get(f"{ruta}?pagina=2")
    assert respuesta.status_code == 200
    assert respuesta.get_json() == {
        "datos": [{"id": 1}],
        "total_registros": 25,
        "pagina": 2,
        "registros_por_pagina": por_pagina,
    }
    consulta, parametros = cursor.consultas[1]
    assert consulta.rstrip().endswith("LIMIT %s OFFSET %s")
    assert parametros[-2:] == [por_pagina, por_pagina]


# Alta de consumibles (validaciones, sin base real)

CONSUMIBLE = {"tipos_consumibles_id": 2, "nombre": "Cable 2.5mm", "cantidad": 10}


def test_crear_consumible_sin_login_responde_401(cliente, base):
    base()
    assert cliente.post("/consumibles/", json=CONSUMIBLE).status_code == 401


@pytest.mark.parametrize("cambio", [
    {"tipos_consumibles_id": None},
    {"tipos_consumibles_id": "2"},
    {"nombre": ""},
    {"nombre": "   "},
    {"cantidad": -1},
    {"cantidad": "10"},
    {"cantidad": True},
    {"marca_id": 0},
    {"obras_id": "1"},
    {"talle": 42},
    {"talle": "12345678901"},
])
def test_crear_consumible_con_datos_invalidos_responde_400(logueado, base, cambio):
    cursor = base()
    respuesta = logueado.post("/consumibles/", json={**CONSUMIBLE, **cambio})
    assert respuesta.status_code == 400
    assert cursor.consultas == []


def test_crear_consumible_con_tipo_inexistente_responde_400(logueado, base):
    base(resultado=None)
    respuesta = logueado.post("/consumibles/", json=CONSUMIBLE)
    assert respuesta.status_code == 400
    assert respuesta.get_json() == {"error": "El tipo de consumible no existe."}


def test_talle_en_consumible_comun_responde_400(logueado, base):
    base(resultado={"id": 2, "tipo": "Cable", "es_proteccion": 0})
    respuesta = logueado.post("/consumibles/", json={**CONSUMIBLE, "talle": "42"})
    assert respuesta.status_code == 400
    assert respuesta.get_json() == {"error": "Solo los elementos de protección llevan talle."}


# Registrar un movimiento (validaciones de los elementos, sin base real)

MOVIMIENTO = {"ubicacion_origen": 1, "ubicacion_destino": 2, "motivo": "Traslado"}


@pytest.mark.parametrize("elementos,mensaje", [
    ([], "El movimiento debe tener al menos una herramienta o un consumible."),
    ([{"tipo": "otro", "id": 1}], "El tipo de un elemento debe ser herramienta o consumible."),
    ([{"tipo": "herramienta", "id": "1"}], "El ID de una herramienta es inválido."),
    ([{"tipo": "consumible", "id": 1}], "La cantidad de un consumible debe ser un entero mayor a 0."),
    ([{"tipo": "consumible", "id": 1, "cantidad": 0}], "La cantidad de un consumible debe ser un entero mayor a 0."),
    ([{"tipo": "consumible", "id": 1, "cantidad": 2.5}], "La cantidad de un consumible debe ser un entero mayor a 0."),
    ([{"tipo": "herramienta", "id": 1}, {"tipo": "herramienta", "id": 1}], "No se puede agregar una herramienta más de una vez."),
    ([{"tipo": "consumible", "id": 4, "cantidad": 1}, {"tipo": "consumible", "id": 4, "cantidad": 2}], "No se puede agregar un consumible más de una vez."),
])
def test_registrar_movimiento_con_elementos_invalidos_responde_400(logueado, base, elementos, mensaje):
    cursor = base()
    respuesta = logueado.post("/movimientos/", json={**MOVIMIENTO, "elementos": elementos})
    assert respuesta.status_code == 400
    assert respuesta.get_json() == {"error": mensaje}
    assert cursor.consultas == []


def test_las_rutas_viejas_de_movimientos_ya_no_existen(logueado, base):
    base()
    assert logueado.post("/movimientos/crear", json={}).status_code == 404
    assert logueado.get("/movimientos/operaciones").status_code == 404


@pytest.mark.parametrize("cambio,mensaje", [
    ({"motivo": "Ingreso"}, "Los ingresos se registran al dar de alta una herramienta o un consumible."),
    ({"motivo": "Paseo"}, "Motivo inválido. Opciones: Traslado, Asignación, Entrega, Devolución, Reparación, Baja."),
    ({"motivo": "Baja"}, "Una baja no tiene destino."),
    ({"ubicacion_destino": None}, "Destino inválido."),
    ({"ubicacion_destino": 1}, "El origen y el destino deben ser diferentes."),
])
def test_reglas_de_origen_y_destino_segun_el_motivo(logueado, base, cambio, mensaje):
    cursor = base()
    respuesta = logueado.post("/movimientos/", json={**MOVIMIENTO, "elementos": [{"tipo": "herramienta", "id": 1}], **cambio})
    assert respuesta.status_code == 400
    assert respuesta.get_json() == {"error": mensaje}
    assert cursor.consultas == []
