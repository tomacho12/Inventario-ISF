from flask import Blueprint ,request, jsonify
from conexion import conectar_deb, abrir_conexion, cerrar_conexion
from utilidades import verificar_json
from errores import mensaje_registro_en_uso
from servicios import obras as obras_servicios
import mysql.connector

obras_db = Blueprint("obras", __name__)
listado_columnas = ["nombre", "ubicacion", "fecha_inicio", "fecha_fin"]

@obras_db.route("/", methods=["GET"])
def obtener_obras():
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        datos = obras_servicios.obtener(cursor)

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@obras_db.route("/<int:id>", methods=["GET"])
def obtener_obras_id(id):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        dato = obras_servicios.obtener_por_id(cursor, id)
        if dato is None:
            return jsonify({"error": "Request not found"}), 404

        return jsonify(dato), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@obras_db.route("/crear", methods=["POST"])
def crear_obra():
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        error = verificar_json(request, listado_columnas)
        if error:
            return jsonify(error), 400

        datos = request.get_json(silent=True)
        obras_servicios.crear(cursor, datos)
        conexion.commit()
        id_creado = cursor.lastrowid
        dato_creado = obras_servicios.obtener_por_id(cursor, id_creado)
        return jsonify(dato_creado), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@obras_db.route("/actualizar/<int:id>", methods=["PUT"])
def actualizar_obra(id):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        error = verificar_json(request, listado_columnas)
        if error:
            return jsonify(error), 400

        datos = request.get_json(silent=True)
        obras_servicios.actualizar(cursor, datos, id)
        conexion.commit()

        dato_actualizado = obras_servicios.obtener_por_id(cursor,id)
        if dato_actualizado is None:
            return jsonify({"error": "Request not found"}), 404
        return jsonify(dato_actualizado), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@obras_db.route("/eliminar/<int:id>", methods=["DELETE"])
def eliminar_obra(id):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        obras_servicios.eliminar(cursor, id)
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