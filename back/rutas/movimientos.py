from flask import Blueprint, request, jsonify
from conexion import abrir_conexion, cerrar_conexion
from utilidades import verificar_json, verificar_token
from servicios import movimientos as movimientos_service
from servicios import herramientas  as herramientas_service
import mysql.connector

movimientos_db = Blueprint("movimientos", __name__)

listado_columnas = ["operacion","herramientas_id","fecha", "ubicacion_origen", "ubicacion_destino", "colaborador", "motivo", "comentario"]

@movimientos_db.route("/", methods=["GET"])
def obtener_movimientos():
    conexion = None
    cursor  = None

    try:
        conexion, cursor = abrir_conexion()
        filtros = request.args
        datos = movimientos_service.obtener_datos(cursor,filtros)

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)

@movimientos_db.route("/<int:id>", methods=["GET"])
def obtener_movimiento_id(id):
    conexion = None
    cursor  = None

    try:
        conexion, cursor = abrir_conexion()
        datos = movimientos_service.obtener_datos_por_id(cursor, id)

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)

@movimientos_db.route("/crear", methods=["POST"])
def crear_movimiento():
    conexion = None
    cursor = None

    try:
        conexion, cursor  = abrir_conexion()

        error = verificar_json(request, listado_columnas)
        if error:
            return jsonify(error), 400

        datos = request.get_json(silent=True)
        movimientos_service.insertar_dato(cursor, datos)
        id_creado = cursor.lastrowid

        herramientas_service.actualizar_ubicacion(cursor, datos["ubicacion_destino"], datos["herramientas_id"])
        conexion.commit() 

        dato_creado = movimientos_service.obtener_datos_por_id(cursor, id_creado)

        return dato_creado
        
    except mysql.connector.IntegrityError as error:
        if error.errno == 1452:
            return jsonify({"error": "Bad request"}), 400
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion,cursor)

@movimientos_db.route("/actualizar/<int:id>", methods=["PUT"])
def actualizar_movimiento(id):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        error = verificar_json(request, listado_columnas)
        if error:
            return jsonify(error), 400
        
        datos = request.get_json(silent=True)
        movimientos_service.actualizar(cursor, datos, id)
        datos_actualizados = movimientos_service.obtener_datos_por_id(cursor, id)
        conexion.commit()
        return jsonify(datos_actualizados), 200

    except mysql.connector.IntegrityError as error:
        if error.errno == 1062:
            return jsonify({"error": "Bad request"}), 400
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@movimientos_db.route("/eliminar/<int:id>", methods=["DELETE"])
def eliminar_movimiento(id):
    conexion = None
    cursor = None

    try:
        conexion, cursor= abrir_conexion()
    
        movimientos_service.eliminar(cursor, id)
        
        if cursor.rowcount == 0:
            return jsonify({"error": "Request not found"}), 404
    
        conexion.commit()
        return "", 204
    
    except mysql.connector.IntegrityError as error:
        if error.errno == 1451:
            return jsonify({"error": "Bad request"}), 400
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@movimientos_db.route("/operaciones", methods = ["GET"])
@verificar_token
def obtener_operaciones(datos_token):
    conexion = None
    cursor  = None

    try:
        conexion, cursor = abrir_conexion()
        filtros = request.args
        print(filtros)
        datos = movimientos_service.obtener_operaciones(cursor, filtros, datos_token["usuario"]["nodo_id"])

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)

@movimientos_db.route("/operaciones/<int:id>", methods=["GET"])
@verificar_token
def obtener_operaciones_id(datos_token,id):
    conexion = None
    cursor  = None

    try:
        conexion, cursor = abrir_conexion()
        datos = movimientos_service.obtener_operaciones_por_id(cursor,id)

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)

@movimientos_db.route("/operaciones/resumen", methods=["GET"])
@verificar_token
def obtener_movimientos_resumen(datos_token):
    conexion = None
    cursor  = None

    try:
        conexion, cursor = abrir_conexion()
        datos = movimientos_service.obtener_resumen(cursor,datos_token["usuario"]["nodo_id"])

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)