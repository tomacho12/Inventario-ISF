from flask import Blueprint, request, jsonify
from conexion import abrir_conexion, cerrar_conexion
from utilidades import verificar_json, verificar_token
from paginacion import leer_pagina
from errores import mensaje_clave_foranea, mensaje_duplicado, mensaje_registro_en_uso
from servicios import herramientas as herramientas_servicios
import mysql.connector

herramientas_db = Blueprint("herramientas", __name__)

listado_columnas = ["tipos_herramientas_id","marca_id","modelo","serie", "fecha_compra", "valor", "estados_id", "obras_id", "comentarios"]

@herramientas_db.route("/", methods=["GET"])
@verificar_token
def obtener_herramientas(datos_token):
    conexion = None
    cursor = None

    try:
        pagina, error = leer_pagina(request.args)
        if error:
            return jsonify({"error": error}), 400

        conexion, cursor = abrir_conexion()
        filtros = request.args
        datos = herramientas_servicios.obtener(cursor, filtros, datos_token["usuario"]["nodo_id"], pagina)

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@herramientas_db.route("/<int:id>", methods=["GET"])
@verificar_token
def obtener_herramientas_id(datos_token, id):
    conexion = None
    cursor = None

    usuario = datos_token["usuario"]
    nodo_id = usuario["nodo_id"]
    es_admin = usuario["rol_id"] == 2

    try:
        conexion, cursor = abrir_conexion()

        datos = herramientas_servicios.obtener_por_id(
            cursor,
            id,
            nodo_id,
            es_admin
        )

        if datos is None:
            return jsonify({"error": "Herramienta no encontrada"}), 404

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@herramientas_db.route("/crear", methods=["POST"])
@verificar_token
def crear_herramientas(datos_token):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        error = verificar_json(request, listado_columnas)
        print(error)
        if error:
            return jsonify(error), 400

        datos = request.get_json(silent=True)

        if not isinstance(datos["marca_id"], int) or isinstance(datos["marca_id"], bool):
            return jsonify({"error": "Tipo de datos incorrecto"}), 400

        for campo in ("estados_id", "obras_id"):
            if (
                not isinstance(datos[campo], int)
                or isinstance(datos[campo], bool)
            ):
                return jsonify({
                    "error": f"El campo {campo} debe ser un entero"
                }), 400

        herramientas_servicios.registrar(cursor, datos, datos_token["usuario"]["nodo_id"])
        conexion.commit()

        id_creado = cursor.lastrowid

        usuario = datos_token["usuario"]
        nodo_id = usuario["nodo_id"]
        es_admin = usuario["rol_id"] == 2

        dato_creado = herramientas_servicios.obtener_por_id(cursor,id_creado,nodo_id,es_admin)

        return jsonify(dato_creado), 200

    except mysql.connector.Error as error:
        if error.errno == 1062:
            return jsonify({"error": mensaje_duplicado(error)}), 400
        if error.errno == 1452:
            return jsonify({"error": mensaje_clave_foranea(error)}), 400
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@herramientas_db.route("/actualizar/<int:id>", methods=["PUT"])
@verificar_token
def actualizar_herramientas(datos_token, id):
    conexion = None
    cursor = None
    usuario = datos_token["usuario"]
    nodo_id = usuario["nodo_id"]
    es_admin = usuario["rol_id"] == 2
    try:
        conexion, cursor = abrir_conexion()

        error = verificar_json(request, listado_columnas)
        if error:
            return jsonify(error), 400

        datos = request.get_json(silent=True)
        herramienta = herramientas_servicios.obtener_por_id(cursor,id,nodo_id,es_admin)

        if herramienta is None:
            return jsonify({"error": "Herramienta no encontrada"}), 404

        herramientas_servicios.actualizar(cursor,datos,id,nodo_id,es_admin)

        conexion.commit()

        dato_actualizado = herramientas_servicios.obtener_por_id(cursor, id, nodo_id, es_admin)
        return jsonify(dato_actualizado), 200

    except mysql.connector.Error as error:
        if error.errno == 1062:
            return jsonify({"error": mensaje_duplicado(error)}), 400
        if error.errno == 1452:
            return jsonify({"error": mensaje_clave_foranea(error)}), 400
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@herramientas_db.route("/eliminar/<int:id>", methods=["DELETE"])
@verificar_token
def eliminar_herramientas(datos_token, id):
    conexion = None
    cursor = None
    usuario = datos_token["usuario"]
    nodo_id = usuario["nodo_id"]
    es_admin = usuario["rol_id"] == 2
    try:
        conexion, cursor = abrir_conexion()
        herramientas_servicios.eliminar(cursor, id, nodo_id, es_admin)

        if cursor.rowcount == 0:
            return jsonify({"error": "Herramienta no encontrada"}), 404

        conexion.commit()
        return "", 204

    except mysql.connector.IntegrityError as error:
        conexion.rollback()

        if error.errno == 1451:
            return jsonify({"error": mensaje_registro_en_uso(error)}), 409

        raise

@herramientas_db.route("/obtenerSerie/<int:id>", methods=["GET"])
@verificar_token
def obtener_ultimo_serie(datos_token, id):
    conexion = None
    cursor = None
    try:
        conexion, cursor = abrir_conexion()
        datos = herramientas_servicios.obtener_ultimo_serial(cursor, id)

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)