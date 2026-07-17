from flask import Blueprint ,request, jsonify
from conexion import  abrir_conexion, cerrar_conexion
from utilidades import verificar_json
from servicios import usuarios as usuarios_servicios
import mysql.connector

usuarios_db = Blueprint("usuarios_db", __name__)
listado_columnas = ["nombre" , "apellido","telefono","email"]

@usuarios_db.route("/", methods=["GET"])
def obtener_estados():
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        datos = usuarios_servicios.obtener(cursor)

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)

@usuarios_db.route("/<int:id>", methods=["GET"])
def obtener_obras_id(id):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        dato = usuarios_servicios.obtener_por_id(cursor, id)

        return jsonify(dato), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)

@usuarios_db.route("/crear", methods=["POST"])
def crear_obra():
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        error = verificar_json(request, listado_columnas)
        if error:
            return jsonify(error), 400
        
        datos = request.get_json(silent=True)
        usuarios_servicios.crear(cursor, datos)
        conexion.commit()
        id_creado = cursor.lastrowid
        dato_creado = usuarios_servicios.obtener_por_id(cursor, id_creado)
        return jsonify(dato_creado), 200

    except mysql.connector.Error as error:
        if error.errno == 1062:
            return jsonify({"error": "Bad request"}), 400
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@usuarios_db.route("/actualizar/<int:id>", methods=["PUT"])
def actualizar_obra(id):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        error = verificar_json(request, listado_columnas)
        if error:
            return jsonify(error), 400
    
        datos = request.get_json(silent=True)
        usuarios_servicios.actualizar(cursor, datos, id)
        conexion.commit()
        
        dato_actualizado = usuarios_servicios.obtener_por_id(cursor,id)
        return jsonify(dato_actualizado), 200
    
    except mysql.connector.IntegrityError as error:
        if error.errno == 1062:
            return jsonify({"error": "Bad request"}), 400 
        print(error)
        return jsonify({"error": "Server error"}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)

@usuarios_db.route("/eliminar/<int:id>", methods=["DELETE"])
def eliminar_obra(id):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        usuarios_servicios.eliminar(cursor, id)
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