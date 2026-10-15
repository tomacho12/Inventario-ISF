from flask import Blueprint ,request, jsonify
from conexion import  abrir_conexion, cerrar_conexion
from utilidades import verificar_json, verificar_token
from servicios import usuarios as usuarios_servicios
import mysql.connector

usuarios_db = Blueprint("usuarios_db", __name__)
listado_columnas = ["nombre" , "apellido","telefono","email"]

@usuarios_db.route("/", methods=["GET"])
@verificar_token
def obtener_usuarios(datos_token):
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

@usuarios_db.route("/logueado", methods=["GET"])
@verificar_token
def obtener_datos_usuario_logeado(datos_token):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        datos = usuarios_servicios.obtener_por_id_loguado(cursor, datos_token["usuario"]["id"])

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)

