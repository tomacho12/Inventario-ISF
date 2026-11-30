from flask import Blueprint, request, jsonify
from conexion import conexion_base
from utilidades import verificar_json, verificar_token
from paginacion import leer_pagina
from servicios import movimientos as movimientos_service
from servicios import herramientas  as herramientas_service
import mysql.connector
import traceback

movimientos_db = Blueprint("movimientos", __name__)

listado_columnas = ["operacion","herramientas_id","fecha", "ubicacion_origen", "ubicacion_destino", "colaborador", "motivo", "comentario"]

NO_ENCONTRADO = {"error": "Request not found"}

# Los errores de MySQL (clave foranea inexistente, etc.) los responden los
# manejadores de errores.py, salvo al registrar una operacion, que tiene su
# propio mensaje porque el front se lo muestra al usuario.


@movimientos_db.route("/", methods=["GET"])
def obtener_movimientos():
    with conexion_base() as (conexion, cursor):
        return jsonify(movimientos_service.obtener_datos(cursor, request.args)), 200


@movimientos_db.route("/<int:id>", methods=["GET"])
def obtener_movimiento_id(id):
    with conexion_base() as (conexion, cursor):
        datos = movimientos_service.obtener_datos_por_id(cursor, id)
        if datos is None:
            return jsonify(NO_ENCONTRADO), 404
        return jsonify(datos), 200


@movimientos_db.route("/crear", methods=["POST"])
def crear_movimiento():
    error = verificar_json(request, listado_columnas)
    if error:
        return jsonify(error), 400

    datos = request.get_json(silent=True)

    with conexion_base() as (conexion, cursor):
        movimientos_service.insertar_dato(cursor, datos)
        id_creado = cursor.lastrowid

        herramientas_service.actualizar_ubicacion(cursor, datos["ubicacion_destino"], datos["herramientas_id"])
        conexion.commit()

        return jsonify(movimientos_service.obtener_datos_por_id(cursor, id_creado)), 200


@movimientos_db.route("/actualizar/<int:id>", methods=["PUT"])
def actualizar_movimiento(id):
    error = verificar_json(request, listado_columnas)
    if error:
        return jsonify(error), 400

    datos = request.get_json(silent=True)

    with conexion_base() as (conexion, cursor):
        movimientos_service.actualizar(cursor, datos, id)
        datos_actualizados = movimientos_service.obtener_datos_por_id(cursor, id)
        if datos_actualizados is None:
            return jsonify(NO_ENCONTRADO), 404

        conexion.commit()
        return jsonify(datos_actualizados), 200


@movimientos_db.route("/eliminar/<int:id>", methods=["DELETE"])
def eliminar_movimiento(id):
    with conexion_base() as (conexion, cursor):
        movimientos_service.eliminar(cursor, id)
        if cursor.rowcount == 0:
            return jsonify(NO_ENCONTRADO), 404

        conexion.commit()
        return "", 204


@movimientos_db.route("/operaciones", methods=["GET"])
@verificar_token
def obtener_operaciones(datos_token):
    pagina, error = leer_pagina(request.args)
    if error:
        return jsonify({"error": error}), 400

    with conexion_base() as (conexion, cursor):
        datos = movimientos_service.obtener_operaciones(cursor, request.args, datos_token["usuario"]["nodo_id"], pagina)
        return jsonify(datos), 200


@movimientos_db.route("/operaciones", methods=["POST"])
@verificar_token
def crear_operacion(datos_token):
    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({"error": "El cuerpo debe ser un JSON válido."}), 400

    campos_obligatorios = [
        "ubicacion_origen",
        "ubicacion_destino",
        "motivo",
        "elementos"
    ]

    for campo in campos_obligatorios:
        if campo not in datos:
            return jsonify({
                "error": f"Falta el campo obligatorio: {campo}."
            }), 400

    origen = datos["ubicacion_origen"]
    destino = datos["ubicacion_destino"]
    elementos = datos["elementos"]
    motivo = datos["motivo"]

    if (
        not isinstance(origen, int)
        or isinstance(origen, bool)
        or origen <= 0
        or not isinstance(destino, int)
        or isinstance(destino, bool)
        or destino <= 0
    ):
        return jsonify({"error": "Origen o destino inválido."}), 400

    if origen == destino:
        return jsonify({
            "error": "El origen y el destino deben ser diferentes."
        }), 400

    if not isinstance(motivo, str) or not motivo.strip():
        return jsonify({"error": "El motivo es obligatorio."}), 400

    if not isinstance(elementos, list) or not elementos:
        return jsonify({
            "error": "La operación debe contener herramientas."
        }), 400

    # En esta primera versión, solo aceptamos herramientas.
    ids_herramientas = []

    for elemento in elementos:
        if not isinstance(elemento, dict):
            return jsonify({"error": "Elemento inválido."}), 400

        if elemento.get("tipo") != "herramienta":
            return jsonify({
                "error": "Por ahora solo se admiten herramientas."
            }), 400

        id_herramienta = elemento.get("id")

        if (
            not isinstance(id_herramienta, int)
            or isinstance(id_herramienta, bool)
            or id_herramienta <= 0
        ):
            return jsonify({
                "error": "El ID de una herramienta es inválido."
            }), 400

        ids_herramientas.append(id_herramienta)

    if len(ids_herramientas) != len(set(ids_herramientas)):
        return jsonify({
            "error": "No se puede agregar una herramienta más de una vez."
        }), 400

    usuario = datos_token["usuario"]

    datos_operacion = {
        "ubicacion_origen": origen,
        "ubicacion_destino": destino,
        "motivo": motivo.strip(),
        "comentario": datos.get("comentario", ""),
        "elementos": ids_herramientas
    }

    try:
        with conexion_base() as (conexion, cursor):
            id_operacion = movimientos_service.registrar_operacion(
                cursor,
                datos_operacion,
                usuario["id"],
                usuario["nodo_id"]
            )
            conexion.commit()

    # conexion_base ya deshizo los cambios (rollback) antes de llegar aca
    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    except mysql.connector.Error:
        traceback.print_exc()
        return jsonify({"error": "No se pudo registrar la operación."}), 500

    return jsonify({
        "mensaje": "Operación registrada correctamente.",
        "operacion": id_operacion
    }), 201


@movimientos_db.route("/operaciones/<int:id>", methods=["GET"])
@verificar_token
def obtener_operaciones_id(datos_token, id):
    with conexion_base() as (conexion, cursor):
        return jsonify(movimientos_service.obtener_operaciones_por_id(cursor, id)), 200


@movimientos_db.route("/operaciones/resumen", methods=["GET"])
@verificar_token
def obtener_movimientos_resumen(datos_token):
    with conexion_base() as (conexion, cursor):
        return jsonify(movimientos_service.obtener_resumen(cursor, datos_token["usuario"]["nodo_id"])), 200
