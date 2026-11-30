from flask import Blueprint, jsonify
from conexion import conexion_base
from utilidades import verificar_token
import servicios.dashboard as servicios_dashboard

dashboard_db = Blueprint("dashboard", __name__)


@dashboard_db.route("resumenes", methods=["GET"])
@verificar_token
def obtener_resumen(datos_token):
    with conexion_base() as (conexion, cursor):
        return jsonify(servicios_dashboard.obtener_resumen(cursor, datos_token["usuario"]["nodo_id"])), 200


@dashboard_db.route("previsualizacionObras", methods=["GET"])
@verificar_token
def obtener_previsualizacion_obras(datos_token):
    with conexion_base() as (conexion, cursor):
        return jsonify(servicios_dashboard.obtener_previsualizacion_obras(cursor, datos_token["usuario"]["nodo_id"])), 200


@dashboard_db.route("ultimosMovimientos", methods=["GET"])
@verificar_token
def obtener_ultimos_movimientos(datos_token):
    with conexion_base() as (conexion, cursor):
        return jsonify(servicios_dashboard.obtener_ultimos_movimientos(cursor, datos_token["usuario"]["nodo_id"])), 200
