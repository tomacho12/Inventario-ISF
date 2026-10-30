from flask import jsonify
from werkzeug.exceptions import HTTPException
import traceback
import re


class BaseNoDisponible(Exception):
    '''Se lanza cuando no se puede conectar con la base de datos'''


def mensaje_clave_foranea(error):
    '''Arma el mensaje para un error 1452 de MySQL (clave foranea que apunta a un registro inexistente)'''
    columna = re.search(r"FOREIGN KEY \(`(\w+)`\)", error.msg)
    if columna is None:
        return "Alguno de los parámetros no existe"
    return f"No existe el valor indicado en {columna.group(1)}"


def mensaje_registro_en_uso(error):
    '''Arma el mensaje para un error 1451 de MySQL (se quiere borrar un registro que otra tabla usa)'''
    tabla = re.search(r"fails \(`\w+`\.`(\w+)`", error.msg)
    if tabla is None:
        return "No se puede eliminar porque tiene registros asociados"
    return f"No se puede eliminar porque tiene registros asociados en la tabla {tabla.group(1)}"


def mensaje_duplicado(error):
    '''Arma el mensaje para un error 1062 de MySQL (valor repetido en una columna unica)'''
    valor = re.search(r"Duplicate entry '(.*)' for key", error.msg)
    if valor is None:
        return "El valor ya existe"
    return f"El valor {valor.group(1)} ya existe"


def registrar_manejadores(app):
    '''Registra los manejadores de errores globales de la aplicacion'''
    @app.errorhandler(BaseNoDisponible)
    def base_no_disponible(error):
        '''Responde 503 en cualquier ruta cuando la base de datos no esta disponible'''
        return jsonify({"error": "La base de datos no está disponible"}), 503

    @app.errorhandler(HTTPException)
    def error_http(error):
        '''Responde en JSON los errores HTTP de Flask (ruta inexistente, metodo no permitido, etc.)'''
        mensajes = {
            404: "Ruta no encontrada",
            405: "Método no permitido"
        }
        return jsonify({"error": mensajes.get(error.code, error.description)}), error.code

    @app.errorhandler(Exception)
    def error_inesperado(error):
        '''Red de seguridad: cualquier error que no atrapo la ruta se responde como JSON 500'''
        traceback.print_exc()
        return jsonify({"error": "Server error"}), 500
