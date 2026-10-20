
from flask import Blueprint, request, jsonify
from conexion import abrir_conexion, cerrar_conexion
from utilidades import verificar_token
from servicios import consumibles as consumibles_service
import mysql.connector

consumibles_db = Blueprint("consumibles", __name__)


@consumibles_db.route("/para-movimiento", methods=["GET"])
@verificar_token
def obtener_consumibles_para_movimiento(datos_token):
    conexion = None
    cursor = None

    try:
        obra = request.args.get("obra")

        if not obra or not obra.isdigit() or int(obra) <= 0:
            return jsonify({
                "error": "La obra de origen es inválida."
            }), 400

        conexion, cursor = abrir_conexion()

        usuario = datos_token["usuario"]

        datos = consumibles_service.obtener_para_movimiento(
            cursor,
            int(obra),
            usuario["nodo_id"]
        )

        return jsonify({"datos": datos}), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({
            "error": "No se pudieron obtener los consumibles."
        }), 500

    finally:
        cerrar_conexion(conexion, cursor)
