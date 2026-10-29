from flask import Blueprint ,request, jsonify
from conexion import conectar_deb, abrir_conexion, cerrar_conexion
from utilidades import verificar_json, verificar_token
from servicios import tipos_herramientas as tipo_herramientas_servicios
import mysql.connector

tipo_herramientas_db = Blueprint("tipos_herramientas", __name__)
listado_columnas = ["tipos"]

@tipo_herramientas_db.route("/", methods=["GET"])
@verificar_token
def obtener_estados(datos_token):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        datos = tipo_herramientas_servicios.obtener(cursor)

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)

@tipo_herramientas_db.route("/<int:id>", methods=["GET"])
@verificar_token
def obtener_obras_id(datos_token, id):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        dato = tipo_herramientas_servicios.obtener_por_id(cursor, id)

        return jsonify(dato), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)

@tipo_herramientas_db.route("/crear", methods=["POST"])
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
        tipo_herramientas_servicios.crear(cursor, datos)
        conexion.commit()
        id_creado = cursor.lastrowid
        dato_creado = tipo_herramientas_servicios.obtener_por_id(cursor, id_creado)
        return jsonify(dato_creado), 200

    except mysql.connector.Error as error:
        if error.errno == 1062:
            return jsonify({"error": "Bad request"}), 400
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@tipo_herramientas_db.route("/actualizar/<int:id>", methods=["PUT"])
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
        tipo_herramientas_servicios.actualizar(cursor, datos, id)
        conexion.commit()
        
        dato_actualizado = tipo_herramientas_servicios.obtener_por_id(cursor,id)
        return jsonify(dato_actualizado), 200
    
    except mysql.connector.IntegrityError as error:
        if error.errno == 1062:
            return jsonify({"error": "Bad request"}), 400 
        print(error)
        return jsonify({"error": "Server error"}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)

@tipo_herramientas_db.route("/eliminar/<int:id>", methods=["DELETE"])
@verificar_token
def eliminar_obra(datos_token, id):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        tipo_herramientas_servicios.eliminar(cursor, id)
        if cursor.rowcount == 0:
            return jsonify({"error": "Request not found"}), 404
    
        conexion.commit()
        return "", 204

    except Exception as error:
        if error.errno == 1451:
            return jsonify({"error": "Cannot delete"}), 400 
        print(error)
        return jsonify({"error": "Server error"}), 500      
    
    finally:
        cerrar_conexion(conexion, cursor)