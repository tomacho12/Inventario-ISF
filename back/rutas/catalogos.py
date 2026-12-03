'''
Rutas comunes para los catalogos: tablas con un id y un solo campo de texto.

Cada catalogo (estados, tipos de herramientas, marca) arma su blueprint con
crear_blueprint_catalogo, en vez de repetir las mismas rutas en cada archivo:

    GET    /                  lista                          (usuario logueado)
    GET    /<id>              uno (404 si no existe)         (usuario logueado)
    POST   /crear             {campo: valor}                 (solo administradores)
    PUT    /actualizar/<id>   {campo: valor}                 (solo administradores)
    DELETE /eliminar/<id>     (si con_eliminar; 409 si otra tabla lo usa) (solo administradores)

Los errores de MySQL los responden los manejadores de errores.py.
'''
from flask import Blueprint, request, jsonify
from conexion import conexion_base
from utilidades import verificar_json, verificar_token, solo_admin
from servicios import catalogos

NO_ENCONTRADO = {"error": "Request not found"}


def crear_blueprint_catalogo(nombre, tabla, campo, con_eliminar=True):
    '''
    nombre: nombre del blueprint en Flask.
    tabla: tabla de la base.
    campo: columna de texto del catalogo (tambien es la clave del JSON).
    con_eliminar: si se expone la ruta de borrado.
    '''
    blueprint = Blueprint(nombre, __name__)

    @blueprint.route("/", methods=["GET"])
    @verificar_token
    def obtener_todos(datos_token):
        with conexion_base() as (conexion, cursor):
            return jsonify(catalogos.obtener(cursor, tabla, campo)), 200

    @blueprint.route("/<int:id>", methods=["GET"])
    @verificar_token
    def obtener_por_id(datos_token, id):
        with conexion_base() as (conexion, cursor):
            dato = catalogos.obtener_por_id(cursor, tabla, campo, id)
            if dato is None:
                return jsonify(NO_ENCONTRADO), 404
            return jsonify(dato), 200

    @blueprint.route("/crear", methods=["POST"])
    @verificar_token
    @solo_admin
    def crear(datos_token):
        error = verificar_json(request, [campo])
        if error:
            return jsonify(error), 400

        valor = request.get_json(silent=True)[campo]
        with conexion_base() as (conexion, cursor):
            catalogos.crear(cursor, tabla, campo, valor)
            conexion.commit()
            return jsonify(catalogos.obtener_por_id(cursor, tabla, campo, cursor.lastrowid)), 200

    @blueprint.route("/actualizar/<int:id>", methods=["PUT"])
    @verificar_token
    @solo_admin
    def actualizar(datos_token, id):
        error = verificar_json(request, [campo])
        if error:
            return jsonify(error), 400

        valor = request.get_json(silent=True)[campo]
        with conexion_base() as (conexion, cursor):
            catalogos.actualizar(cursor, tabla, campo, id, valor)
            conexion.commit()
            dato = catalogos.obtener_por_id(cursor, tabla, campo, id)
            if dato is None:
                return jsonify(NO_ENCONTRADO), 404
            return jsonify(dato), 200

    if con_eliminar:
        @blueprint.route("/eliminar/<int:id>", methods=["DELETE"])
        @verificar_token
        @solo_admin
        def eliminar(datos_token, id):
            with conexion_base() as (conexion, cursor):
                catalogos.eliminar(cursor, tabla, id)
                if cursor.rowcount == 0:
                    return jsonify(NO_ENCONTRADO), 404
                conexion.commit()
                return "", 204

    return blueprint
