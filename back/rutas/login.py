from flask import Blueprint, request, jsonify
from dotenv import load_dotenv
from conexion import conexion_base
from servicios import login as servcios_login
from utilidades import hasher_config, verify_password, verificar_json, poner_cookie_de_sesion

auth_db = Blueprint("login", __name__)
load_dotenv()

CREDENCIALES_INCORRECTAS = {"error": "Email o Contraseña incorrectos."}


@auth_db.route("/", methods=["POST"])
def ingresar():
    error = verificar_json(request, ["email", "password"])
    if error:
        return jsonify(error), 400

    datos = request.get_json(silent=True)

    # Verificar que este el email registrado
    with conexion_base() as (conexion, cursor):
        usuario = servcios_login.obtener_por_email(cursor, datos["email"])

    if usuario is None:
        return jsonify(CREDENCIALES_INCORRECTAS), 401

    # Verificar que la contraseña sea correcta
    if verify_password(usuario["password_hash"], datos["password"], hasher_config()) is False:
        return jsonify(CREDENCIALES_INCORRECTAS), 401

    # Se revisa despues de la contraseña, para no revelar que el email existe
    if not usuario["activo"]:
        return jsonify({"error": "Tu usuario está desactivado. Consultá con un administrador."}), 403

    respuesta = jsonify({
        "mensaje": "Inicio de sesión exitoso",
        "usuario": {
            "id": usuario["id"],
            "nombre": usuario["nombre"],
            "apellido": usuario["apellido"],
            "email": usuario["email"],
            "rol_id": usuario["rol_id"],
            "nodo_id": usuario["nodo_id"],
            "activo": usuario["activo"]
        }
    })
    poner_cookie_de_sesion(respuesta, usuario)

    return respuesta, 200


@auth_db.route("/logout", methods=["POST"])
def salir():
    '''
    Cierra la sesion borrando la cookie del token. La borra el back porque es
    httponly: el JS del front no la puede tocar.
    '''
    respuesta = jsonify({"mensaje": "Sesión cerrada"})
    respuesta.delete_cookie("token", httponly=True, secure=False, samesite="Lax")
    return respuesta, 200
