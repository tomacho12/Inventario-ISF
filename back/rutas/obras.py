from flask import Blueprint, request, jsonify
from conexion import abrir_conexion, cerrar_conexion
from utilidades import verificar_json, verificar_token
from errores import mensaje_registro_en_uso
from servicios import obras as obras_servicios
import mysql.connector

obras_db = Blueprint("obras", __name__)
listado_columnas = ["nombre", "ubicacion", "fecha_inicio", "fecha_fin"]


def datos_usuario(datos_token):
    '''Devuelve (nodo_id, es_admin) del usuario logueado'''
    usuario = datos_token["usuario"]
    return usuario["nodo_id"], usuario["rol_id"] == 2


@obras_db.route("/", methods=["GET"])
@verificar_token
def obtener_obras(datos_token):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()
        nodo_id, _ = datos_usuario(datos_token)

        datos = obras_servicios.obtener(cursor, nodo_id)

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)


@obras_db.route("/<int:id>", methods=["GET"])
@verificar_token
def obtener_obras_id(datos_token, id):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()
        nodo_id, es_admin = datos_usuario(datos_token)

        dato = obras_servicios.obtener_por_id(cursor, id, nodo_id, es_admin)
        if dato is None:
            return jsonify({"error": "Request not found"}), 404

        return jsonify(dato), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)


@obras_db.route("/crear", methods=["POST"])
@verificar_token
def crear_obra(datos_token):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        error = verificar_json(request, listado_columnas)
        if error:
            return jsonify(error), 400

        datos = request.get_json(silent=True)
        nodo_id, es_admin = datos_usuario(datos_token)

        obras_servicios.crear(cursor, datos, nodo_id)
        conexion.commit()

        id_creado = cursor.lastrowid
        dato_creado = obras_servicios.obtener_por_id(cursor, id_creado, nodo_id, es_admin)
        return jsonify(dato_creado), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)


@obras_db.route("/actualizar/<int:id>", methods=["PUT"])
@verificar_token
def actualizar_obra(datos_token, id):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        error = verificar_json(request, listado_columnas)
        if error:
            return jsonify(error), 400

        datos = request.get_json(silent=True)
        nodo_id, es_admin = datos_usuario(datos_token)

        obras_servicios.actualizar(cursor, datos, id, nodo_id, es_admin)
        conexion.commit()

        dato_actualizado = obras_servicios.obtener_por_id(cursor, id, nodo_id, es_admin)
        if dato_actualizado is None:
            return jsonify({"error": "Request not found"}), 404

        return jsonify(dato_actualizado), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)


@obras_db.route("/eliminar/<int:id>", methods=["DELETE"])
@verificar_token
def eliminar_obra(datos_token, id):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()
        nodo_id, es_admin = datos_usuario(datos_token)

        obras_servicios.eliminar(cursor, id, nodo_id, es_admin)
        if cursor.rowcount == 0:
            return jsonify({"error": "Request not found"}), 404

        conexion.commit()
        return "", 204

    except mysql.connector.Error as error:
        if error.errno == 1451:
            return jsonify({"error": mensaje_registro_en_uso(error)}), 409
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)
