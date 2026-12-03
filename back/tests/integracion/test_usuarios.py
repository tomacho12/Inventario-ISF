'''Gestion de usuarios y permisos por rol contra la base real'''
from conftest import CONTRASENIA_PRUEBA

NUEVO = {
    "nombre": "Ana", "apellido": "Pérez", "email": "Ana.Perez@Example.com", "telefono": "11 5555-0000",
    "password": "clave-nueva", "rol_id": 1, "nodo_id": 2, "activo": True,
}


def test_admin_lista_todos_los_usuarios_con_rol_y_nodo(admin, consultar):
    usuarios = admin.get("/usuarios/").get_json()

    assert len(usuarios) == consultar("SELECT COUNT(*) AS total FROM usuarios")[0]["total"]
    assert all("password_hash" not in u for u in usuarios)
    del_admin = next(u for u in usuarios if u["email"] == "admin@example.com")
    assert (del_admin["rol"], del_admin["nodo"]) == ("ADMINISTRADOR", "Casa Central")


def test_usuario_estandar_no_puede_listar_usuarios(estandar):
    assert estandar.get("/usuarios/").status_code == 403


def test_colaboradores_son_solo_del_nodo_y_sin_datos_de_contacto(estandar, consultar):
    colaboradores = estandar.get("/usuarios/colaboradores").get_json()

    del_nodo = consultar("SELECT id FROM usuarios WHERE nodo_id = 1 AND activo")
    assert {c["id"] for c in colaboradores} == {u["id"] for u in del_nodo}
    assert all(set(c) == {"id", "nombre", "apellido"} for c in colaboradores)


def test_opciones_trae_roles_y_nodos(admin):
    opciones = admin.get("/usuarios/opciones").get_json()
    assert [r["rol"] for r in opciones["roles"]] == ["ESTANDAR", "ADMINISTRADOR"]
    assert {n["nombre"] for n in opciones["nodos"]} >= {"Casa Central", "Nodo Norte", "Nodo Sur"}


def test_crear_usuario_y_que_pueda_iniciar_sesion(admin, cliente, base_limpia):
    respuesta = admin.post("/usuarios/", json=NUEVO)

    assert respuesta.status_code == 201, respuesta.get_json()
    creado = respuesta.get_json()
    assert (creado["email"], creado["rol"], creado["nodo"], creado["activo"]) == ("ana.perez@example.com", "ESTANDAR", "Nodo Norte", 1)

    cliente.delete_cookie("token")
    login = cliente.post("/", json={"email": "ana.perez@example.com", "password": "clave-nueva"})
    assert login.status_code == 200
    assert login.get_json()["usuario"]["nodo_id"] == 2


def test_email_repetido_responde_400(admin):
    respuesta = admin.post("/usuarios/", json={**NUEVO, "email": "tomas.gomez@example.com"})
    assert respuesta.status_code == 400
    assert "tomas.gomez@example.com" in respuesta.get_json()["error"]


def test_un_usuario_desactivado_no_puede_iniciar_sesion(admin, cliente, consultar, base_limpia):
    tomas = consultar("SELECT * FROM usuarios WHERE email = 'tomas.gomez@example.com'")[0]
    datos = {campo: tomas[campo] for campo in ("nombre", "apellido", "telefono", "email", "rol_id", "nodo_id")}

    respuesta = admin.put(f"/usuarios/{tomas['id']}", json={**datos, "activo": False})
    assert respuesta.status_code == 200, respuesta.get_json()

    cliente.delete_cookie("token")
    login = cliente.post("/", json={"email": "tomas.gomez@example.com", "password": CONTRASENIA_PRUEBA})
    assert login.status_code == 403


def test_cambiar_rol_y_contrasenia(admin, cliente, consultar, base_limpia):
    tomas = consultar("SELECT * FROM usuarios WHERE email = 'tomas.gomez@example.com'")[0]
    datos = {campo: tomas[campo] for campo in ("nombre", "apellido", "telefono", "email", "nodo_id")}

    admin.put(f"/usuarios/{tomas['id']}", json={**datos, "rol_id": 2, "activo": True, "password": "otra-clave"})

    cliente.delete_cookie("token")
    assert cliente.post("/", json={"email": "tomas.gomez@example.com", "password": CONTRASENIA_PRUEBA}).status_code == 401
    login = cliente.post("/", json={"email": "tomas.gomez@example.com", "password": "otra-clave"})
    assert login.get_json()["usuario"]["rol_id"] == 2


def test_editar_sin_contrasenia_no_la_cambia(admin, cliente, consultar, base_limpia):
    tomas = consultar("SELECT * FROM usuarios WHERE email = 'tomas.gomez@example.com'")[0]
    datos = {campo: tomas[campo] for campo in ("nombre", "apellido", "email", "rol_id", "nodo_id")}

    admin.put(f"/usuarios/{tomas['id']}", json={**datos, "telefono": "11 0000-0000", "activo": True})

    cliente.delete_cookie("token")
    assert cliente.post("/", json={"email": "tomas.gomez@example.com", "password": CONTRASENIA_PRUEBA}).status_code == 200


def test_usuario_estandar_no_puede_crear_catalogos_pero_si_verlos(estandar):
    assert estandar.post("/estados/crear", json={"estado": "Nuevo"}).status_code == 403
    assert estandar.get("/estados/").status_code == 200


# ---- Nodo de trabajo: el administrador puede operar en cualquier nodo ----

def test_logueado_trae_el_nodo_de_trabajo(admin):
    datos = admin.get("/usuarios/logueado").get_json()
    assert (datos["nodo_trabajo_id"], datos["nodo_trabajo"]) == (1, "Casa Central")


def test_admin_cambia_de_nodo_y_ve_las_obras_de_ese_nodo(admin, consultar):
    respuesta = admin.post("/usuarios/nodo-de-trabajo", json={"nodo_id": 2})
    assert respuesta.get_json() == {"nodo_id": 2, "nodo": "Nodo Norte"}

    obras = admin.get("/obras/?por_pagina=100").get_json()
    obras = obras["datos"] if isinstance(obras, dict) else obras
    del_nodo_2 = consultar("SELECT id FROM obras WHERE nodo_id = 2")
    assert {o["id"] for o in obras} >= {o["id"] for o in del_nodo_2}

    datos = admin.get("/usuarios/logueado").get_json()
    # Sigue siendo del nodo 1; solo cambia donde trabaja
    assert (datos["nodo_id"], datos["nodo_trabajo_id"], datos["nodo_trabajo"]) == (1, 2, "Nodo Norte")


def test_admin_registra_un_movimiento_en_otro_nodo(admin, consultar, base_limpia):
    origen, destino = (consultar("SELECT id FROM obras WHERE nombre = %s", (nombre,))[0]["id"]
                       for nombre in ("Obra Escuela", "Depósito Norte"))
    herramienta = consultar("SELECT id FROM herramientas WHERE obras_id = %s LIMIT 1", (origen,))[0]["id"]
    cuerpo = {
        "ubicacion_origen": origen, "ubicacion_destino": destino, "motivo": "Traslado",
        "elementos": [{"tipo": "herramienta", "id": herramienta}],
    }

    # Desde el nodo 1 no puede: el origen es de otro nodo
    assert admin.post("/movimientos/", json=cuerpo).status_code == 400

    admin.post("/usuarios/nodo-de-trabajo", json={"nodo_id": 2})
    respuesta = admin.post("/movimientos/", json=cuerpo)
    assert respuesta.status_code == 201, respuesta.get_json()
    assert consultar("SELECT obras_id FROM herramientas WHERE id = %s", (herramienta,))[0]["obras_id"] == destino


def test_usuario_estandar_no_puede_cambiar_de_nodo(estandar):
    assert estandar.post("/usuarios/nodo-de-trabajo", json={"nodo_id": 2}).status_code == 403
