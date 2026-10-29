from flask import Blueprint, request, jsonify
from conexion import abrir_conexion, cerrar_conexion
from utilidades import verificar_json, verificar_token
from servicios import marca as marca_servicios
import mysql.connector


marca_db = Blueprint("marca", __name__)

listado_columnas = ["nombre"]

@marca_db.route("/", methods=["GET"])
@verificar_token
def obtener_marca(datos_token):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()
        filtros = request.args
        datos = marca_servicios.obtener(cursor)
        
        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500

    finally:
        cerrar_conexion(conexion, cursor)   

@marca_db.route("/<int:id>", methods=["GET"])
@verificar_token
def obtener_marca_id(datos_token, id):
    conexion = None
    cursor = None
    try:
        conexion, cursor = abrir_conexion()
        datos = marca_servicios.obtener_por_id(cursor, id)
        
        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@marca_db.route("/crear", methods=["POST"])
@verificar_token
def crear_marca(datos_token):
    conexion = None
    cursor = None
    try:
        conexion, cursor = abrir_conexion()

        error = verificar_json(request, listado_columnas)
        print(error)
        if error:
            return jsonify(error), 400

        datos = request.get_json(silent=True)
        marca_servicios.registrar(cursor, datos)    
        conexion.commit()

        id_creado = cursor.lastrowid
        dato_creado = marca_servicios.obtener_por_id(cursor, id_creado)
        
        return jsonify(dato_creado), 200

    except mysql.connector.IntegrityError as error:
        # El 1062 es el codigo de error asociado a una request invalida
        if error.errno == 1062:
            return jsonify({"error": "Bad request"}), 400
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@marca_db.route("/actualizar/<int:id>", methods=["PUT"])
@verificar_token
def actualizar_marca(datos_token, id):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        error = verificar_json(request, listado_columnas)
        if error:
            return jsonify(error), 400
    
        datos = request.get_json(silent=True)
        marca_servicios.actualizar(cursor, datos, id)
        conexion.commit()
        
        dato_actualizado = marca_servicios.obtener_por_id(cursor,id)
        return jsonify(dato_actualizado), 200
    
    except mysql.connector.IntegrityError as error:
        if error.errno == 1062:
            return jsonify({"error": "Bad request"}), 400 
        print(error)
        return jsonify({"error": "Server error"}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)