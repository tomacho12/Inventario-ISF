from flask import Blueprint ,request, jsonify
from conexion import conectar_deb, abrir_conexion, cerrar_conexion
from utilidades import verificar_json
import servicios.dashboard as servicios_dashboard 
import mysql.connector

dashboard_db = Blueprint("dashboard", __name__)

@dashboard_db.route("/resumenes", methods =["GET"])
def obtener_resumen():
    conexion = None
    cursor = None
    try:
        conexion, cursor = abrir_conexion()
        datos_resumen = servicios_dashboard.obtener_resumen(cursor)
        
        return jsonify(datos_resumen), 200

    except mysql.connector.IntegrityError as error:
        # El 1062 es el codigo de error asociado a una request invalida
        if error.errno == 1062:
            return jsonify({"error": "Bad request"}), 400
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)


@dashboard_db.route("/previsualizacionObras", methods =["GET"])
def obtener_previsualizacion_obras():
    conexion = None
    cursor = None
    try:
        conexion, cursor = abrir_conexion()
        datos_obras = servicios_dashboard.obtener_previsualizacion_obras(cursor)
        
        return jsonify(datos_obras), 200

    except mysql.connector.IntegrityError as error:
        # El 1062 es el codigo de error asociado a una request invalida
        if error.errno == 1062:
            return jsonify({"error": "Bad request"}), 400
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@dashboard_db.route("/ultimosMovimientos", methods =["GET"])
def obtener_ultimos_movimientos():
    conexion = None
    cursor = None
    try:
        conexion, cursor = abrir_conexion()
        datos_obras = servicios_dashboard.obtener_ultimos_movimientos(cursor)
        
        return jsonify(datos_obras), 200

    except mysql.connector.IntegrityError as error:
        # El 1062 es el codigo de error asociado a una request invalida
        if error.errno == 1062:
            return jsonify({"error": "Bad request"}), 400
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)