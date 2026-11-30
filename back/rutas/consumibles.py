from flask import Blueprint, request, jsonify
from conexion import abrir_conexion, cerrar_conexion
from utilidades import verificar_token
from paginacion import leer_pagina
from servicios import consumibles as consumibles_service
import mysql.connector

consumibles_db = Blueprint("consumibles", __name__)


def leer_id_opcional(nombre):
    '''
    Lee un parametro de la query que debe ser un id positivo.
    Devuelve (valor, error): valor es None si no vino el parametro.
    '''
    valor = request.args.get(nombre)
    if valor is None or valor == "":
        return None, None
    if not valor.isdigit() or int(valor) <= 0:
        return None, f"El parámetro {nombre} es inválido."
    return int(valor), None


@consumibles_db.route("/", methods=["GET"])
@verificar_token
def obtener_consumibles(datos_token):
    '''
    Lista los consumibles del nodo del usuario.

    Parametros opcionales de la query:
        pagina: numero de pagina (por defecto 1).
        tipo: id del tipo de consumible (ej. el de calzado de seguridad).
        obra: id de la obra donde estan.
        con_stock: "true" para excluir los que tienen cantidad 0.
        talle: talle exacto (solo elementos de proteccion).
        buscar: texto a buscar en el nombre, el modelo o la marca.
    '''
    conexion = None
    cursor = None

    try:
        pagina, error = leer_pagina(request.args)
        if error:
            return jsonify({"error": error}), 400

        tipo_id, error = leer_id_opcional("tipo")
        if error:
            return jsonify({"error": error}), 400

        obra_id, error = leer_id_opcional("obra")
        if error:
            return jsonify({"error": error}), 400

        con_stock = request.args.get("con_stock", "false").lower()
        if con_stock not in ("true", "false"):
            return jsonify({
                "error": "El parámetro con_stock debe ser true o false."
            }), 400

        talle = request.args.get("talle", "").strip() or None
        if talle is not None and len(talle) > 10:
            return jsonify({"error": "El parámetro talle es inválido."}), 400

        buscar = request.args.get("buscar", "").strip() or None

        conexion, cursor = abrir_conexion()

        datos = consumibles_service.obtener(
            cursor,
            datos_token["usuario"]["nodo_id"],
            pagina=pagina,
            tipo_id=tipo_id,
            obra_id=obra_id,
            con_stock=con_stock == "true",
            talle=talle,
            buscar=buscar
        )

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({
            "error": "No se pudieron obtener los consumibles."
        }), 500

    finally:
        cerrar_conexion(conexion, cursor)
