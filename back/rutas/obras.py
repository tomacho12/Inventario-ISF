from flask import Blueprint, request, jsonify
from conexion import conexion_base
from utilidades import verificar_json, verificar_token, es_admin
from servicios import obras as obras_servicios
from servicios import obra_detalle

obras_db = Blueprint("obras", __name__)
listado_columnas = ["nombre", "ubicacion", "fecha_inicio", "fecha_fin"]

NO_ENCONTRADA = {"error": "Request not found"}

# Los errores de MySQL (por ejemplo, borrar una obra en uso -> 409) los
# responden los manejadores de errores.py.


def datos_usuario(datos_token):
    '''Devuelve (nodo_id, es_admin) del usuario logueado'''
    usuario = datos_token["usuario"]
    return usuario["nodo_id"], es_admin(datos_token)


@obras_db.route("/", methods=["GET"])
@verificar_token
def obtener_obras(datos_token):
    nodo_id, _ = datos_usuario(datos_token)

    with conexion_base() as (conexion, cursor):
        return jsonify(obras_servicios.obtener(cursor, nodo_id)), 200


@obras_db.route("/<int:id>", methods=["GET"])
@verificar_token
def obtener_obras_id(datos_token, id):
    nodo_id, es_admin = datos_usuario(datos_token)

    with conexion_base() as (conexion, cursor):
        dato = obras_servicios.obtener_por_id(cursor, id, nodo_id, es_admin)
        if dato is None:
            return jsonify(NO_ENCONTRADA), 404
        return jsonify(dato), 200


@obras_db.route("/crear", methods=["POST"])
@verificar_token
def crear_obra(datos_token):
    error = verificar_json(request, listado_columnas)
    if error:
        return jsonify(error), 400

    datos = request.get_json(silent=True)
    nodo_id, es_admin = datos_usuario(datos_token)

    with conexion_base() as (conexion, cursor):
        obras_servicios.crear(cursor, datos, nodo_id)
        conexion.commit()

        dato_creado = obras_servicios.obtener_por_id(cursor, cursor.lastrowid, nodo_id, es_admin)
        return jsonify(dato_creado), 200


@obras_db.route("/actualizar/<int:id>", methods=["PUT"])
@verificar_token
def actualizar_obra(datos_token, id):
    error = verificar_json(request, listado_columnas)
    if error:
        return jsonify(error), 400

    datos = request.get_json(silent=True)
    nodo_id, es_admin = datos_usuario(datos_token)

    with conexion_base() as (conexion, cursor):
        obras_servicios.actualizar(cursor, datos, id, nodo_id, es_admin)
        conexion.commit()

        dato_actualizado = obras_servicios.obtener_por_id(cursor, id, nodo_id, es_admin)
        if dato_actualizado is None:
            return jsonify(NO_ENCONTRADA), 404
        return jsonify(dato_actualizado), 200


@obras_db.route("/eliminar/<int:id>", methods=["DELETE"])
@verificar_token
def eliminar_obra(datos_token, id):
    nodo_id, es_admin = datos_usuario(datos_token)

    with conexion_base() as (conexion, cursor):
        obras_servicios.eliminar(cursor, id, nodo_id, es_admin)
        if cursor.rowcount == 0:
            return jsonify(NO_ENCONTRADA), 404

        conexion.commit()
        return "", 204


@obras_db.route("/<int:id>/detalle", methods=["GET"])
@verificar_token
def detalle_obra(datos_token, id):
    nodo_id, admin = datos_usuario(datos_token)

    with conexion_base() as (conexion, cursor):
        # Solo obras del nodo de trabajo, tambien para administradores
        if not obras_servicios.obra_es_del_nodo(cursor, id, nodo_id):
            return jsonify(NO_ENCONTRADA), 404
        return jsonify(obra_detalle.detalle(cursor, id, admin)), 200


@obras_db.route("/precio/<int:consumible_id>", methods=["PUT"])
@verificar_token
def precio_consumible(datos_token, consumible_id):
    nodo_id, admin = datos_usuario(datos_token)
    if not admin:
        return jsonify({"error": "Solo para administradores."}), 403
    precio = (request.get_json(silent=True) or {}).get("precio")
    if type(precio) not in (int, float) or not 0 <= precio < 10**8:
        return jsonify({"error": "Precio inválido."}), 400

    with conexion_base() as (conexion, cursor):
        if not obra_detalle.poner_precio(cursor, consumible_id, nodo_id, precio):
            return jsonify(NO_ENCONTRADA), 404
        conexion.commit()
        return jsonify({"precio": precio}), 200
