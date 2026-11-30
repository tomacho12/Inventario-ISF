import mysql.connector
from contextlib import contextmanager
import os
from dotenv import load_dotenv
from errores import BaseNoDisponible

load_dotenv()

def conectar_deb():
    try:
        conexion= mysql.connector.connect(
            host= os.getenv("HOST"),
            user= os.getenv("USER_DB"),
            password=  os.getenv("PASSWORD_DB"),
            database= os.getenv("BBDD")
        )
        return conexion
    
    except mysql.connector.Error as e:
          print("Error al intentar conectarte con la base de datos: ", e)

def abrir_conexion():
    '''Se encarga de abrir la conexion con la base de datos'''
    conexion = conectar_deb()
    if conexion is None:
        raise BaseNoDisponible("No se pudo conectar con la base de datos")
    cursor = conexion.cursor(dictionary=True)
    return conexion, cursor

def cerrar_conexion(conexion, cursor):
    '''Se encarga de cerrar las conexiones tanto la conexion como el cursor'''
    if cursor is not None:
        cursor.close()
    if conexion is not None:
        conexion.close()


@contextmanager
def conexion_base():
    '''
    Abre una conexion para usar en una ruta y la cierra siempre al terminar.

    Si algo falla adentro, deshace los cambios sin confirmar (rollback) y deja
    pasar el error: los manejadores de errores.py lo convierten en la
    respuesta HTTP que corresponde (400, 409, 500 o 503).

    Uso:
        with conexion_base() as (conexion, cursor):
            ...
    '''
    conexion, cursor = abrir_conexion()
    try:
        yield conexion, cursor
    except Exception:
        conexion.rollback()
        raise
    finally:
        cerrar_conexion(conexion, cursor)
