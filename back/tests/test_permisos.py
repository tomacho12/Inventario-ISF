'''Permisos por rol (lo que un usuario estandar no puede hacer) y validaciones de usuarios, sin base real'''
import pytest

USUARIO = {
    "nombre": "Ana", "apellido": "Perez", "email": "ana@example.com", "telefono": "1234",
    "password": "secreta1", "rol_id": 1, "nodo_id": 1, "activo": True,
}


@pytest.mark.parametrize("metodo,ruta,cuerpo", [
    ("post", "/estados/crear", {"estado": "Nuevo"}),
    ("put", "/estados/actualizar/1", {"estado": "Otro"}),
    ("delete", "/estados/eliminar/1", None),
    ("post", "/marca/crear", {"nombre": "Nueva"}),
    ("post", "/tiposherramientas/crear", {"tipos": "Nuevo"}),
    ("get", "/usuarios/", None),
    ("get", "/usuarios/opciones", None),
    ("post", "/usuarios/", USUARIO),
    ("put", "/usuarios/3", USUARIO),
    ("post", "/usuarios/nodo-de-trabajo", {"nodo_id": 2}),
])
def test_usuario_estandar_no_puede_gestionar_responde_403(logueado_estandar, base, metodo, ruta, cuerpo):
    cursor = base()
    pedir = getattr(logueado_estandar, metodo)
    respuesta = pedir(ruta, json=cuerpo) if cuerpo else pedir(ruta)
    assert respuesta.status_code == 403
    assert respuesta.get_json() == {"error": "Solo un administrador puede hacer esto."}
    assert cursor.consultas == []


@pytest.mark.parametrize("ruta", ["/estados/", "/marca/", "/tiposherramientas/", "/tiposconsumibles/", "/usuarios/colaboradores"])
def test_catalogos_y_colaboradores_piden_login(cliente, base, ruta):
    base(resultado=[])
    assert cliente.get(ruta).status_code == 401


@pytest.mark.parametrize("ruta", ["/estados/", "/marca/", "/usuarios/colaboradores"])
def test_usuario_estandar_puede_ver_catalogos(logueado_estandar, base, ruta):
    base(resultado=[])
    assert logueado_estandar.get(ruta).status_code == 200


@pytest.mark.parametrize("cambio,mensaje", [
    ({"nombre": " "}, "El campo nombre es obligatorio (hasta 45 caracteres)."),
    ({"email": "sin-arroba"}, "El email no es válido."),
    ({"password": "123"}, "La contraseña debe tener al menos 6 caracteres."),
    ({"rol_id": "2"}, "El campo rol_id es obligatorio y debe ser un id válido."),
    ({"activo": "si"}, "El campo activo debe ser true o false."),
])
def test_crear_usuario_con_datos_invalidos_responde_400(logueado, base, cambio, mensaje):
    cursor = base()
    respuesta = logueado.post("/usuarios/", json={**USUARIO, **cambio})
    assert respuesta.status_code == 400
    assert respuesta.get_json() == {"error": mensaje}
    assert cursor.consultas == []


def test_admin_no_puede_quitarse_el_rol_ni_desactivarse(logueado, base):
    # El token de "logueado" es del usuario 1, administrador
    base()
    sin_rol = logueado.put("/usuarios/1", json={**USUARIO, "rol_id": 1})
    desactivado = logueado.put("/usuarios/1", json={**USUARIO, "rol_id": 2, "activo": False})
    assert sin_rol.status_code == desactivado.status_code == 400


def test_logout_borra_la_cookie_y_ya_no_se_puede_entrar(logueado, base):
    base(resultado=[])
    respuesta = logueado.post("/logout")

    assert respuesta.status_code == 200
    assert "token=;" in respuesta.headers["Set-Cookie"]
    assert logueado.get("/usuarios/colaboradores").status_code == 401


@pytest.mark.parametrize("cuerpo", [{}, {"nodo_id": "2"}, {"nodo_id": 0}, {"nodo_id": True}])
def test_nodo_de_trabajo_con_id_invalido_responde_400(logueado, base, cuerpo):
    cursor = base()
    respuesta = logueado.post("/usuarios/nodo-de-trabajo", json=cuerpo)
    assert respuesta.status_code == 400
    assert cursor.consultas == []


def test_nodo_de_trabajo_inexistente_o_inactivo_responde_400(logueado, base):
    base(resultado=None)
    respuesta = logueado.post("/usuarios/nodo-de-trabajo", json={"nodo_id": 99})
    assert respuesta.status_code == 400
    assert respuesta.get_json() == {"error": "El nodo no existe o no está activo."}
    assert "Set-Cookie" not in respuesta.headers


def test_admin_cambia_de_nodo_y_recibe_un_token_nuevo(logueado, base):
    import jwt, os
    base(resultado={"id": 2, "nombre": "Nodo Norte"})
    respuesta = logueado.post("/usuarios/nodo-de-trabajo", json={"nodo_id": 2})

    assert respuesta.status_code == 200
    assert respuesta.get_json() == {"nodo_id": 2, "nodo": "Nodo Norte"}
    token = respuesta.headers["Set-Cookie"].split("token=")[1].split(";")[0]
    usuario = jwt.decode(token, os.getenv("SECRET_KEY"), algorithms=["HS256"])["usuario"]
    assert (usuario["id"], usuario["rol_id"], usuario["nodo_id"]) == (1, 2, 2)
