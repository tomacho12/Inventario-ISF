from flask import Blueprint, jsonify
from conexion import conexion_base
from utilidades import verificar_token
from servicios import tipos_consumibles as tipos_consumibles_servicios

tipos_consumibles_db = Blueprint("tipos_consumibles", __name__)


@tipos_consumibles_db.route("/", methods=["GET"])
@verificar_token
def obtener_tipos_consumibles(datos_token):
    with conexion_base() as (conexion, cursor):
        return jsonify(tipos_consumibles_servicios.obtener(cursor)), 200
