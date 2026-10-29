from flask import Blueprint, request, jsonify
from conexion import abrir_conexion, cerrar_conexion
from utilidades import verificar_json, verificar_token
from servicios import movimientos as movimientos_service
from servicios import herramientas  as herramientas_service
import mysql.connector

movimientos_db = Blueprint("movimientos", __name__)

listado_columnas = ["operacion","herramientas_id","fecha", "ubicacion_origen", "ubicacion_destino", "colaborador", "motivo", "comentario"]

@movimientos_db.route("/", methods=["GET"])
@verificar_token
def obtener_movimientos(datos_token):
    conexion = None
    cursor  = None

    try:
        conexion, cursor = abrir_conexion()
        filtros = request.args
        datos = movimientos_service.obtener_datos(cursor,filtros)

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)

@movimientos_db.route("/<int:id>", methods=["GET"])
@verificar_token
def obtener_movimiento_id(datos_token, id):
    conexion = None
    cursor  = None

    try:
        conexion, cursor = abrir_conexion()
        datos = movimientos_service.obtener_datos_por_id(cursor, id)

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)

@movimientos_db.route("/crear", methods=["POST"])
@verificar_token
def crear_movimiento(datos_token):
    conexion = None
    cursor = None

    try:
        conexion, cursor  = abrir_conexion()

        error = verificar_json(request, listado_columnas)
        if error:
            return jsonify(error), 400

        datos = request.get_json(silent=True)
        movimientos_service.insertar_dato(cursor, datos)
        id_creado = cursor.lastrowid

        herramientas_service.actualizar_ubicacion(cursor, datos["ubicacion_destino"], datos["herramientas_id"])
        conexion.commit() 

        dato_creado = movimientos_service.obtener_datos_por_id(cursor, id_creado)

        return dato_creado
        
    except mysql.connector.IntegrityError as error:
        if error.errno == 1452:
            return jsonify({"error": "Bad request"}), 400
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion,cursor)

@movimientos_db.route("/actualizar/<int:id>", methods=["PUT"])
@verificar_token
def actualizar_movimiento(datos_token, id):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        error = verificar_json(request, listado_columnas)
        if error:
            return jsonify(error), 400
        
        datos = request.get_json(silent=True)
        movimientos_service.actualizar(cursor, datos, id)
        datos_actualizados = movimientos_service.obtener_datos_por_id(cursor, id)
        conexion.commit()
        return jsonify(datos_actualizados), 200

    except mysql.connector.IntegrityError as error:
        if error.errno == 1062:
            return jsonify({"error": "Bad request"}), 400
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@movimientos_db.route("/eliminar/<int:id>", methods=["DELETE"])
@verificar_token
def eliminar_movimiento(datos_token, id):
    conexion = None
    cursor = None

    try:
        conexion, cursor= abrir_conexion()
    
        movimientos_service.eliminar(cursor, id)
        
        if cursor.rowcount == 0:
            return jsonify({"error": "Request not found"}), 404
    
        conexion.commit()
        return "", 204
    
    except mysql.connector.IntegrityError as error:
        if error.errno == 1451:
            return jsonify({"error": "Bad request"}), 400
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@movimientos_db.route("/operaciones", methods = ["GET"])
@verificar_token
def obtener_operaciones(datos_token):
    conexion = None
    cursor  = None

    try:
        conexion, cursor = abrir_conexion()
        filtros = request.args
        print(filtros)
        datos = movimientos_service.obtener_operaciones(cursor, filtros, datos_token["usuario"]["nodo_id"])

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)

@movimientos_db.route("/operaciones", methods=["POST"])
@verificar_token
def crear_operacion(datos_token):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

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

        id_operacion = movimientos_service.registrar_operacion(
            cursor,
            datos_operacion,
            usuario["id"],
            usuario["nodo_id"]
        )

        conexion.commit()

        return jsonify({
            "mensaje": "Operación registrada correctamente.",
            "operacion": id_operacion
        }), 201

    except ValueError as error:
        if conexion:
            conexion.rollback()

        return jsonify({"error": str(error)}), 400

    except mysql.connector.Error as error:
        if conexion:
            conexion.rollback()

        print(error)
        return jsonify({
            "error": "No se pudo registrar la operación."
        }), 500

    finally:
        cerrar_conexion(conexion, cursor)

@movimientos_db.route("/operaciones/<int:id>", methods=["GET"])
@verificar_token
def obtener_operaciones_id(datos_token,id):
    conexion = None
    cursor  = None

    try:
        conexion, cursor = abrir_conexion()
        datos = movimientos_service.obtener_operaciones_por_id(cursor,id)

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)

@movimientos_db.route("/operaciones/resumen", methods=["GET"])
@verificar_token
def obtener_movimientos_resumen(datos_token):
    conexion = None
    cursor  = None

    try:
        conexion, cursor = abrir_conexion()
        datos = movimientos_service.obtener_resumen(cursor,datos_token["usuario"]["nodo_id"])

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)