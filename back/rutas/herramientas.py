from flask import Blueprint, request, jsonify
from conexion import conexion_base
from utilidades import verificar_json, verificar_token, es_admin
from paginacion import leer_pagina
from servicios import herramientas as herramientas_servicios
from servicios import obras as obras_servicios
from servicios import movimientos as movimientos_servicios

herramientas_db = Blueprint("herramientas", __name__)

listado_columnas = ["tipos_herramientas_id","marca_id","modelo","serie", "fecha_compra", "valor", "estados_id", "obras_id", "comentarios"]

NO_ENCONTRADA = {"error": "Herramienta no encontrada"}


def datos_usuario(datos_token):
    '''Devuelve (nodo_id, es_admin) del usuario logueado'''
    usuario = datos_token["usuario"]
    return usuario["nodo_id"], es_admin(datos_token)


def es_entero(valor):
    return isinstance(valor, int) and not isinstance(valor, bool)


@herramientas_db.route("/", methods=["GET"])
@verificar_token
def obtener_herramientas(datos_token):
    pagina, error = leer_pagina(request.args)
    if error:
        return jsonify({"error": error}), 400

    with conexion_base() as (conexion, cursor):
        datos = herramientas_servicios.obtener(cursor, request.args, datos_token["usuario"]["nodo_id"], pagina)
        return jsonify(datos), 200


@herramientas_db.route("/<int:id>", methods=["GET"])
@verificar_token
def obtener_herramientas_id(datos_token, id):
    nodo_id, es_admin = datos_usuario(datos_token)

    with conexion_base() as (conexion, cursor):
        datos = herramientas_servicios.obtener_por_id(cursor, id, nodo_id, es_admin)
        if datos is None:
            return jsonify(NO_ENCONTRADA), 404
        return jsonify(datos), 200


@herramientas_db.route("/crear", methods=["POST"])
@verificar_token
def crear_herramientas(datos_token):
    error = verificar_json(request, listado_columnas)
    if error:
        return jsonify(error), 400

    datos = request.get_json(silent=True)

    if not es_entero(datos["marca_id"]):
        return jsonify({"error": "Tipo de datos incorrecto"}), 400

    for campo in ("estados_id", "obras_id"):
        if not es_entero(datos[campo]):
            return jsonify({"error": f"El campo {campo} debe ser un entero"}), 400

    nodo_id, es_admin = datos_usuario(datos_token)

    with conexion_base() as (conexion, cursor):
        if not obras_servicios.obra_es_del_nodo(cursor, datos["obras_id"], nodo_id):
            return jsonify({"error": "La obra no existe en tu nodo."}), 400

        herramientas_servicios.registrar(cursor, datos, nodo_id)
        herramienta_id = cursor.lastrowid

        # El alta queda en el historial como un ingreso a la obra
        movimientos_servicios.registrar_ingreso(
            cursor, datos["obras_id"], datos_token["usuario"]["id"], nodo_id,
            "Alta de herramienta", herramientas=[herramienta_id]
        )
        conexion.commit()

        dato_creado = herramientas_servicios.obtener_por_id(cursor, herramienta_id, nodo_id, es_admin)
        return jsonify(dato_creado), 200


@herramientas_db.route("/actualizar/<int:id>", methods=["PUT"])
@verificar_token
def actualizar_herramientas(datos_token, id):
    error = verificar_json(request, listado_columnas)
    if error:
        return jsonify(error), 400

    datos = request.get_json(silent=True)
    nodo_id, es_admin = datos_usuario(datos_token)

    with conexion_base() as (conexion, cursor):
        herramienta = herramientas_servicios.obtener_por_id(cursor, id, nodo_id, es_admin)
        if herramienta is None:
            return jsonify(NO_ENCONTRADA), 404

        # La ubicacion solo cambia con un movimiento, para que quede en el historial
        if datos["obras_id"] != herramienta["obras_id"]:
            return jsonify({
                "error": "La obra de una herramienta se cambia registrando un movimiento."
            }), 400

        herramientas_servicios.actualizar(cursor, datos, id, nodo_id, es_admin)
        conexion.commit()

        dato_actualizado = herramientas_servicios.obtener_por_id(cursor, id, nodo_id, es_admin)
        return jsonify(dato_actualizado), 200


@herramientas_db.route("/eliminar/<int:id>", methods=["DELETE"])
@verificar_token
def eliminar_herramientas(datos_token, id):
    nodo_id, es_admin = datos_usuario(datos_token)

    with conexion_base() as (conexion, cursor):
        if herramientas_servicios.obtener_por_id(cursor, id, nodo_id, es_admin) is None:
            return jsonify(NO_ENCONTRADA), 404

        # Solo se borra una herramienta cargada por error (sin mas historial que
        # su alta). Si ya se movio, se da de baja con un movimiento.
        if herramientas_servicios.tiene_movimientos_ademas_del_ingreso(cursor, id):
            return jsonify({
                "error": "No se puede eliminar porque tiene movimientos. "
                         "Para sacarla del inventario registrá una baja."
            }), 409

        herramientas_servicios.borrar_ingreso(cursor, id)
        herramientas_servicios.eliminar(cursor, id, nodo_id, es_admin)
        conexion.commit()
        return "", 204


@herramientas_db.route("/obtenerSerie/<int:id>", methods=["GET"])
@verificar_token
def obtener_ultimo_serie(datos_token, id):
    with conexion_base() as (conexion, cursor):
        return jsonify(herramientas_servicios.obtener_ultimo_serial(cursor, id)), 200
