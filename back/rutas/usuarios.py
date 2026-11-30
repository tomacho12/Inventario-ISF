from flask import Blueprint, jsonify
from conexion import conexion_base
from utilidades import verificar_token
from servicios import usuarios as usuarios_servicios

usuarios_db = Blueprint("usuarios_db", __name__)


@usuarios_db.route("/", methods=["GET"])
@verificar_token
def obtener_usuarios(datos_token):
    with conexion_base() as (conexion, cursor):
        return jsonify(usuarios_servicios.obtener(cursor)), 200


@usuarios_db.route("/logueado", methods=["GET"])
@verificar_token
def obtener_datos_usuario_logeado(datos_token):
    with conexion_base() as (conexion, cursor):
        datos = usuarios_servicios.obtener_por_id_loguado(cursor, datos_token["usuario"]["id"])
        return jsonify(datos), 200
