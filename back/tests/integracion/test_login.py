'''Login real contra la base: hash argon2, cookie con el token y permisos'''
from conftest import ADMIN


def test_login_correcto_devuelve_el_usuario_y_la_cookie(cliente):
    respuesta = cliente.post("/", json=ADMIN)

    assert respuesta.status_code == 200
    assert respuesta.get_json()["usuario"]["email"] == ADMIN["email"]
    assert "token=" in respuesta.headers["Set-Cookie"]


def test_login_con_contrasenia_incorrecta_responde_401(cliente):
    respuesta = cliente.post("/", json={**ADMIN, "password": "otra"})
    assert respuesta.status_code == 401


def test_con_la_cookie_del_login_se_accede_a_rutas_protegidas(admin):
    respuesta = admin.get("/usuarios/logueado")
    assert respuesta.status_code == 200


def test_sin_login_las_rutas_protegidas_responden_401(cliente):
    assert cliente.get("/herramientas/").status_code == 401
    assert cliente.get("/consumibles/").status_code == 401
