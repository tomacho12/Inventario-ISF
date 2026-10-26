from flask import Blueprint, request, jsonify
from conexion import abrir_conexion, cerrar_conexion
from utilidades import verificar_json, verificar_token
from servicios import herramientas as herramientas_servicios
import mysql.connector

herramientas_db = Blueprint("herramientas", __name__)

listado_columnas = ["tipos_herramientas_id","marca_id","modelo","serie", "fecha_compra", "valor", "estados_id", "obras_id", "comentarios"]


@herramientas_db.route("/", methods=["GET"])
@verificar_token
def obtener_herramientas(datos_token):
    conexion = None
    cursor = None

    usuario = datos_token["usuario"]
    nodo_id = usuario["nodo_id"]
    es_admin = usuario["rol_id"] == 2
    filtros = request.args

    # Validar el filtro de nodo enviado por el administrador.
    nodo_filtro = filtros.get("nodo")

    if es_admin and nodo_filtro:
        try:
            if int(nodo_filtro) <= 0:
                raise ValueError
        except ValueError:
            return jsonify({"error": "Nodo inválido"}), 400

    try:
        conexion, cursor = abrir_conexion()

        datos = herramientas_servicios.obtener(
            cursor,
            filtros,
            nodo_id,
            es_admin
        )

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({"Error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)


@herramientas_db.route("/<int:id>", methods=["GET"])
@verificar_token
def obtener_herramientas_id(datos_token, id):
    conexion = None
    cursor = None
    usuario = datos_token["usuario"]
    nodo_id = usuario["nodo_id"]
    es_admin = usuario["rol_id"] == 2
    try:
        conexion, cursor = abrir_conexion()
        datos = datos = herramientas_servicios.obtener_por_id(cursor, id, nodo_id, es_admin)

        if datos is None:
            return jsonify({"error": "Request not found"}), 404

        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@herramientas_db.route("/crear", methods=["POST"])
@verificar_token
def crear_herramientas(datos_token):
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        error = verificar_json(request, listado_columnas)
        print(error)
        if error:
            return jsonify(error), 400

        datos = request.get_json(silent=True)

        if type(datos["marca_id"]) != str:
            return jsonify({"error": "Tipo de datos incorrecto"}), 400

        id_marca = herramientas_servicios.obtener_id_marca(cursor, datos["marca_id"])
        if id_marca is None:
            return jsonify({"error": "Marca no encontrada"}), 400
        datos["marca_id"] = id_marca["ID"]

        if not datos["estados_id"].isdigit():
            return jsonify({"error": "Estado incorrecto"}), 400
        datos["estados_id"] = int(datos["estados_id"])

        if not datos["obras_id"].isdigit():
            return jsonify({"error": "Obra incorrecta"}), 400
        datos["obras_id"] = int(datos["obras_id"])

        print("DATOS", request.get_json(silent=True))
        herramientas_servicios.registrar(cursor, datos, datos_token["usuario"]["nodo_id"])    
        print("INSERT EJECUTRADO")
        conexion.commit()
        print("COMMIT REALIZADO")
        id_creado = cursor.lastrowid
        dato_creado = herramientas_servicios.obtener_por_id(cursor, id_creado)
        
        return jsonify(dato_creado), 200

    except mysql.connector.IntegrityError as error:
        # El 1062 es el codigo de error asociado a una request invalida
        if error.errno == 1062:
            return jsonify({"error": "Bad request"}), 400
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)

@herramientas_db.route("/actualizar/<int:id>", methods=["PUT"])
@verificar_token
def actualizar_herramientas(datos_token, id):
    conexion = None
    cursor = None
    usuario = datos_token["usuario"]
    nodo_id = usuario["nodo_id"]
    es_admin = usuario["rol_id"] == 2
    try:
        conexion, cursor = abrir_conexion()

        error = verificar_json(request, listado_columnas)
        if error:
            return jsonify(error), 400
    
        datos = request.get_json(silent=True)
        herramientas_servicios.actualizar(cursor, datos, id, nodo_id, es_admin)

        if cursor.rowcount == 0:
            return jsonify({"error": "Request not found"}), 404

        conexion.commit()
        
        dato_actualizado = herramientas_servicios.obtener_por_id(cursor, id, nodo_id, es_admin)
        return jsonify(dato_actualizado), 200
    
    except mysql.connector.IntegrityError as error:
        if error.errno == 1062:
            return jsonify({"error": "Bad request"}), 400 
        print(error)
        return jsonify({"error": "Server error"}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)
    
@herramientas_db.route("/eliminar/<int:id>", methods=["DELETE"])
@verificar_token
def eliminar_herramientas(datos_token, id):
    conexion = None
    cursor = None
    usuario = datos_token["usuario"]
    nodo_id = usuario["nodo_id"]
    es_admin = usuario["rol_id"] == 2
    try:
        conexion, cursor = abrir_conexion()
        herramientas_servicios.eliminar(cursor, id, nodo_id, es_admin)

        if cursor.rowcount == 0:
            return jsonify({"error": "Herramienta no encontrada"}), 404

        conexion.commit()
        return "", 204

    except mysql.connector.IntegrityError as error:
        conexion.rollback()

        if error.errno == 1451:
            return jsonify({
                "error": "No se puede eliminar la herramienta porque tiene movimientos asociados."
            }), 409

        raise      

@herramientas_db.route("/obtenerSerie/<int:id>", methods=["GET"])
@verificar_token
def obtener_ultimo_serie(datos_token, id):
    conexion = None
    cursor = None
    try:
        conexion, cursor = abrir_conexion()
        datos = herramientas_servicios.obtener_ultimo_serial(cursor, id)
        
        return jsonify(datos), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500

    finally:
        cerrar_conexion(conexion, cursor)