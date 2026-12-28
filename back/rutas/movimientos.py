from flask import Blueprint, request, jsonify
from conexion import conexion_base
from utilidades import verificar_token
from paginacion import leer_pagina
from servicios import movimientos as movimientos_service
from servicios.movimientos import ESTADOS_BAJA
import mysql.connector
import traceback

movimientos_db = Blueprint("movimientos", __name__)

# Un movimiento es un traslado de herramientas y/o consumibles de una obra a otra.
#   GET  /movimientos/          listado paginado
#   POST /movimientos/          registrar un movimiento
#   GET  /movimientos/<id>      lo que viajo en el movimiento
#   GET  /movimientos/resumen   totales del mes


# Motivos de un movimiento. "Ingreso" no se registra a mano: lo crea el alta
# de una herramienta o de un consumible. "Baja" no tiene destino.
MOTIVOS = ("Traslado", "Asignación", "Entrega", "Devolución", "Reparación", "Baja")


def es_id(valor):
    return isinstance(valor, int) and not isinstance(valor, bool) and valor > 0


def leer_elementos(elementos):
    '''
    Separa los elementos del movimiento en herramientas y consumibles.

    Cada elemento es {"tipo": "herramienta", "id": 7}
    o {"tipo": "consumible", "id": 25, "cantidad": 3}.

    Devuelve (herramientas, consumibles, error): herramientas es una lista de
    ids, consumibles una lista de (id, cantidad) y error un mensaje o None.
    '''
    if not isinstance(elementos, list) or not elementos:
        return None, None, "El movimiento debe tener al menos una herramienta o un consumible."

    herramientas = []
    consumibles = []

    for elemento in elementos:
        if not isinstance(elemento, dict):
            return None, None, "Elemento inválido."

        tipo = elemento.get("tipo")
        if tipo == "herramienta":
            if not es_id(elemento.get("id")):
                return None, None, "El ID de una herramienta es inválido."
            herramientas.append(elemento["id"])

        elif tipo == "consumible":
            if not es_id(elemento.get("id")):
                return None, None, "El ID de un consumible es inválido."
            if not es_id(elemento.get("cantidad")):
                return None, None, "La cantidad de un consumible debe ser un entero mayor a 0."
            consumibles.append((elemento["id"], elemento["cantidad"]))

        else:
            return None, None, "El tipo de un elemento debe ser herramienta o consumible."

    if len(herramientas) != len(set(herramientas)):
        return None, None, "No se puede agregar una herramienta más de una vez."

    ids_consumibles = [id_consumible for id_consumible, _ in consumibles]
    if len(ids_consumibles) != len(set(ids_consumibles)):
        return None, None, "No se puede agregar un consumible más de una vez."

    return herramientas, consumibles, None


@movimientos_db.route("/", methods=["GET"])
@verificar_token
def obtener_movimientos(datos_token):
    pagina, error = leer_pagina(request.args)
    if error:
        return jsonify({"error": error}), 400

    with conexion_base() as (conexion, cursor):
        datos = movimientos_service.obtener_movimientos(cursor, request.args, datos_token["usuario"]["nodo_id"], pagina)
        return jsonify(datos), 200


@movimientos_db.route("/", methods=["POST"])
@verificar_token
def crear_movimiento(datos_token):
    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({"error": "El cuerpo debe ser un JSON válido."}), 400

    for campo in ("ubicacion_origen", "motivo", "elementos"):
        if campo not in datos:
            return jsonify({"error": f"Falta el campo obligatorio: {campo}."}), 400

    motivo = datos["motivo"]
    if not isinstance(motivo, str) or not motivo.strip():
        return jsonify({"error": "El motivo es obligatorio."}), 400
    motivo = motivo.strip()

    if motivo == "Ingreso":
        return jsonify({
            "error": "Los ingresos se registran al dar de alta una herramienta o un consumible."
        }), 400
    if motivo not in MOTIVOS:
        return jsonify({"error": f"Motivo inválido. Opciones: {', '.join(MOTIVOS)}."}), 400

    origen = datos["ubicacion_origen"]
    destino = datos.get("ubicacion_destino")

    if not es_id(origen):
        return jsonify({"error": "Origen inválido."}), 400

    if motivo == "Baja":
        if destino is not None:
            return jsonify({"error": "Una baja no tiene destino."}), 400
    else:
        if not es_id(destino):
            return jsonify({"error": "Destino inválido."}), 400
        if origen == destino:
            return jsonify({"error": "El origen y el destino deben ser diferentes."}), 400

    herramientas, consumibles, error = leer_elementos(datos["elementos"])
    if error:
        return jsonify({"error": error}), 400

    # Herramientas rotas: "rotas" viajan al destino, "rotas_baja" se dan de baja
    rotas = datos.get("rotas", [])
    rotas_baja = datos.get("rotas_baja", [])
    for lista in (rotas, rotas_baja):
        if not isinstance(lista, list) or not all(es_id(i) and i in herramientas for i in lista):
            return jsonify({"error": "Las herramientas rotas deben ser parte del movimiento."}), 400
    if set(rotas) & set(rotas_baja) or (motivo == "Baja" and (rotas or rotas_baja)):
        return jsonify({"error": "Combinación inválida de herramientas rotas."}), 400

    estado_baja = datos.get("estado_baja")
    if motivo == "Baja" and herramientas and estado_baja not in ESTADOS_BAJA:
        return jsonify({
            "error": f"Para dar de baja herramientas indicá el estado: {', '.join(ESTADOS_BAJA)}."
        }), 400

    usuario = datos_token["usuario"]
    datos_movimiento = {
        "ubicacion_origen": origen,
        "ubicacion_destino": destino,
        "motivo": motivo,
        "comentario": datos.get("comentario", ""),
        "estado_baja": estado_baja,
        "herramientas": herramientas,
        "consumibles": consumibles,
    }

    try:
        with conexion_base() as (conexion, cursor):
            movimiento_id = None
            viajan = [i for i in herramientas if i not in rotas_baja]
            if viajan or consumibles:
                movimiento_id = movimientos_service.registrar_movimiento(
                    cursor, {**datos_movimiento, "herramientas": viajan},
                    usuario["id"], usuario["nodo_id"])
            if rotas:
                movimientos_service.marcar_rotas(cursor, rotas)
                movimientos_service.anotar_rotas(cursor, movimiento_id, rotas)
            # Las rotas sin arreglo quedan en un movimiento de baja aparte
            if rotas_baja:
                id_baja = movimientos_service.registrar_movimiento(
                    cursor, {**datos_movimiento, "ubicacion_destino": None, "motivo": "Baja",
                             "estado_baja": "Rota", "herramientas": rotas_baja, "consumibles": []},
                    usuario["id"], usuario["nodo_id"])
                movimiento_id = movimiento_id or id_baja
            conexion.commit()

    # conexion_base ya deshizo los cambios (rollback) antes de llegar aca
    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    except mysql.connector.Error:
        traceback.print_exc()
        return jsonify({"error": "No se pudo registrar el movimiento."}), 500

    return jsonify({
        "mensaje": "Movimiento registrado correctamente.",
        "id": movimiento_id
    }), 201


@movimientos_db.route("/<int:id>", methods=["GET"])
@verificar_token
def obtener_detalle_movimiento(datos_token, id):
    with conexion_base() as (conexion, cursor):
        detalle = movimientos_service.obtener_detalle(cursor, id, datos_token["usuario"]["nodo_id"])
        if detalle is None:
            return jsonify({"error": "Movimiento no encontrado"}), 404
        return jsonify(detalle), 200


@movimientos_db.route("/resumen", methods=["GET"])
@verificar_token
def obtener_movimientos_resumen(datos_token):
    with conexion_base() as (conexion, cursor):
        return jsonify(movimientos_service.obtener_resumen(cursor, datos_token["usuario"]["nodo_id"])), 200
