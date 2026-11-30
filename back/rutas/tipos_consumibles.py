from flask import Blueprint, jsonify
from conexion import abrir_conexion, cerrar_conexion
from servicios import tipos_consumibles as tipos_consumibles_servicios
import mysql.connector

tipos_consumibles_db = Blueprint("tipos_consumibles", __name__)


@tipos_consumibles_db.route("/", methods=["GET"])
def obtener_tipos_consumibles():
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        datos = tipos_consumibles_servicios.obtener(cursor)

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)
