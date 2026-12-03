from flask import Blueprint, jsonify, request
from conexion import conexion_base
from utilidades import verificar_token, solo_admin, hasher_config, hash_password, poner_cookie_de_sesion
from servicios import usuarios as usuarios_servicios
import re

usuarios_db = Blueprint("usuarios_db", __name__)

# GET  /usuarios/logueado       los datos del usuario logueado     (cualquiera)
# POST /usuarios/nodo-de-trabajo  elegir en que nodo opera         (solo administradores)
# GET  /usuarios/colaboradores  id y nombre de los de su nodo      (cualquiera; para filtros)
# GET  /usuarios/               todos los usuarios                 (solo administradores)
# GET  /usuarios/opciones       roles y nodos para el formulario   (solo administradores)
# POST /usuarios/               crear                              (solo administradores)
# PUT  /usuarios/<id>           editar, cambiar rol o desactivar   (solo administradores)
#
# No se borran usuarios: se desactivan (activo = false), porque quedan en el
# historial de movimientos. Un usuario desactivado no puede iniciar sesion.

LARGO_MINIMO_PASSWORD = 6
EMAIL_VALIDO = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
NO_ENCONTRADO = {"error": "Usuario no encontrado"}


def es_id(valor):
    return isinstance(valor, int) and not isinstance(valor, bool) and valor > 0


def validar_usuario(datos, es_alta):
    '''
    Valida el cuerpo de un alta o una edicion. Devuelve un mensaje de error o None.
    En el alta la contraseña es obligatoria; en la edicion es opcional (si no
    viene, no se cambia).
    '''
    if not isinstance(datos, dict):
        return "El cuerpo debe ser un JSON válido."

    for campo, largo in (("nombre", 45), ("apellido", 45)):
        valor = datos.get(campo)
        if not isinstance(valor, str) or not valor.strip() or len(valor) > largo:
            return f"El campo {campo} es obligatorio (hasta {largo} caracteres)."

    email = datos.get("email")
    if not isinstance(email, str) or len(email) > 100 or not EMAIL_VALIDO.match(email.strip()):
        return "El email no es válido."

    telefono = datos.get("telefono")
    if telefono is not None and (not isinstance(telefono, str) or len(telefono) > 20):
        return "El teléfono debe ser texto (hasta 20 caracteres)."

    for campo in ("rol_id", "nodo_id"):
        if not es_id(datos.get(campo)):
            return f"El campo {campo} es obligatorio y debe ser un id válido."

    if not isinstance(datos.get("activo", True), bool):
        return "El campo activo debe ser true o false."

    password = datos.get("password")
    if es_alta or password is not None:
        if not isinstance(password, str) or len(password) < LARGO_MINIMO_PASSWORD:
            return f"La contraseña debe tener al menos {LARGO_MINIMO_PASSWORD} caracteres."

    return None


def limpiar(datos):
    datos["nombre"] = datos["nombre"].strip()
    datos["apellido"] = datos["apellido"].strip()
    datos["email"] = datos["email"].strip().lower()
    if isinstance(datos.get("telefono"), str):
        datos["telefono"] = datos["telefono"].strip() or None
    return datos


@usuarios_db.route("/logueado", methods=["GET"])
@verificar_token
def obtener_datos_usuario_logeado(datos_token):
    with conexion_base() as (conexion, cursor):
        datos = usuarios_servicios.obtener_por_id_loguado(
            cursor, datos_token["usuario"]["id"], datos_token["usuario"]["nodo_id"])
        return jsonify(datos), 200


@usuarios_db.route("/nodo-de-trabajo", methods=["POST"])
@verificar_token
@solo_admin
def elegir_nodo_de_trabajo(datos_token):
    '''
    Un administrador puede operar en cualquier nodo. Todo el back usa el nodo_id
    del token como "el nodo en el que se trabaja" (stock, obras, movimientos...),
    asi que elegir otro nodo es emitir un token nuevo con ese nodo_id.
    Cuerpo: {"nodo_id": 2}
    '''
    datos = request.get_json(silent=True)
    nodo_id = datos.get("nodo_id") if isinstance(datos, dict) else None
    if not es_id(nodo_id):
        return jsonify({"error": "El campo nodo_id es obligatorio y debe ser un id válido."}), 400

    with conexion_base() as (conexion, cursor):
        nodo = usuarios_servicios.obtener_nodo_activo(cursor, nodo_id)

    if nodo is None:
        return jsonify({"error": "El nodo no existe o no está activo."}), 400

    respuesta = jsonify({"nodo_id": nodo["id"], "nodo": nodo["nombre"]})
    poner_cookie_de_sesion(respuesta, {**datos_token["usuario"], "nodo_id": nodo["id"]})
    return respuesta, 200


@usuarios_db.route("/colaboradores", methods=["GET"])
@verificar_token
def obtener_colaboradores(datos_token):
    with conexion_base() as (conexion, cursor):
        return jsonify(usuarios_servicios.obtener_colaboradores(cursor, datos_token["usuario"]["nodo_id"])), 200


@usuarios_db.route("/", methods=["GET"])
@verificar_token
@solo_admin
def obtener_usuarios(datos_token):
    with conexion_base() as (conexion, cursor):
        return jsonify(usuarios_servicios.obtener(cursor)), 200


@usuarios_db.route("/opciones", methods=["GET"])
@verificar_token
@solo_admin
def obtener_opciones(datos_token):
    with conexion_base() as (conexion, cursor):
        return jsonify(usuarios_servicios.obtener_opciones(cursor)), 200


@usuarios_db.route("/", methods=["POST"])
@verificar_token
@solo_admin
def crear_usuario(datos_token):
    datos = request.get_json(silent=True)
    error = validar_usuario(datos, es_alta=True)
    if error:
        return jsonify({"error": error}), 400

    datos = limpiar(datos)
    password_hash = hash_password(datos["password"], hasher_config())

    # Un email repetido o un rol/nodo inexistente los responde el manejador de MySQL (400)
    with conexion_base() as (conexion, cursor):
        usuario_id = usuarios_servicios.crear(cursor, datos, password_hash)
        conexion.commit()
        return jsonify(usuarios_servicios.obtener_por_id(cursor, usuario_id)), 201


@usuarios_db.route("/<int:id>", methods=["PUT"])
@verificar_token
@solo_admin
def actualizar_usuario(datos_token, id):
    datos = request.get_json(silent=True)
    error = validar_usuario(datos, es_alta=False)
    if error:
        return jsonify({"error": error}), 400

    datos = limpiar(datos)
    datos.setdefault("activo", True)

    # Un administrador no puede quitarse a sí mismo el rol ni desactivarse:
    # podría quedar el sistema sin nadie que gestione usuarios.
    if id == datos_token["usuario"]["id"]:
        if datos["rol_id"] != datos_token["usuario"]["rol_id"] or not datos["activo"]:
            return jsonify({"error": "No podés quitarte el rol de administrador ni desactivarte a vos mismo."}), 400

    password_hash = None
    if datos.get("password") is not None:
        password_hash = hash_password(datos["password"], hasher_config())

    with conexion_base() as (conexion, cursor):
        if usuarios_servicios.obtener_por_id(cursor, id) is None:
            return jsonify(NO_ENCONTRADO), 404

        usuarios_servicios.actualizar(cursor, id, datos, password_hash)
        conexion.commit()
        return jsonify(usuarios_servicios.obtener_por_id(cursor, id)), 200
