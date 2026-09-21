from flask import Blueprint ,request, jsonify
from conexion import conectar_deb, abrir_conexion, cerrar_conexion
from utilidades import verificar_json
import servicios.dashboard as servicios_dashboard 
import mysql.connector
from utilidades import verificar_token


dashboard_db = Blueprint("dashboard", __name__)

@dashboard_db.route("resumenes", methods =["GET"])
@verificar_token
def obtener_resumen(datos_token):
    conexion = None
    cursor = None
    try:
        conexion, cursor = abrir_conexion()
        datos_resumen = servicios_dashboard.obtener_resumen(cursor, datos_token["usuario"]["nodo_id"])


        return jsonify(datos_resumen), 200

    except mysql.connector.IntegrityError as error:
        # El 1062 es el codigo de error asociado a una request invalida
        if error.errno == 1062:
            return jsonify({"error": "Bad request"}), 400
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)


@dashboard_db.route("previsualizacionObras", methods =["GET"])
@verificar_token
def obtener_previsualizacion_obras(datos_token):
    conexion = None
    cursor = None
    try:
        conexion, cursor = abrir_conexion()
        datos_obras = servicios_dashboard.obtener_previsualizacion_obras(cursor,datos_token["usuario"]["nodo_id"])
        
        return jsonify(datos_obras), 200

    except mysql.connector.IntegrityError as error:
        # El 1062 es el codigo de error asociado a una request invalida
        if error.errno == 1062:
            return jsonify({"error": "Bad request"}), 400
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@dashboard_db.route("ultimosMovimientos", methods =["GET"])
@verificar_token
def obtener_ultimos_movimientos(datos_token):
    conexion = None
    cursor = None
    try:
        conexion, cursor = abrir_conexion()
        datos_obras = servicios_dashboard.obtener_ultimos_movimientos(cursor,datos_token["usuario"]["nodo_id"])
        
        return jsonify(datos_obras), 200

    except mysql.connector.IntegrityError as error:
        # El 1062 es el codigo de error asociado a una request invalida
        if error.errno == 1062:
            return jsonify({"error": "Bad request"}), 400
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)