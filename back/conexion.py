import mysql.connector
from mysql.connector import pooling
from contextlib import contextmanager
import os
from dotenv import load_dotenv
from errores import BaseNoDisponible

load_dotenv()

# Pool de conexiones: abrir una conexion nueva a MySQL tarda ~50 ms y la
# consulta en si menos de 1 ms, asi que se reusan conexiones ya abiertas.
TAMANIO_POOL = 10
_pool = None
_config_pool = None


def _configuracion():
    return {
        "host": os.getenv("HOST"),
        "user": os.getenv("USER_DB"),
        "password": os.getenv("PASSWORD_DB"),
        "database": os.getenv("BBDD"),
    }


def conectar_deb():
    '''
    Devuelve una conexion del pool (o None si MySQL no responde).
    Al cerrarla vuelve al pool, que deshace lo que haya quedado sin confirmar.
    El pool se crea la primera vez y se vuelve a crear si cambia la
    configuracion (por ejemplo, los tests apuntan a otra base).
    '''
    global _pool, _config_pool
    config = _configuracion()

    try:
        if _pool is None or config != _config_pool:
            _pool = pooling.MySQLConnectionPool(pool_size=TAMANIO_POOL, **config)
            _config_pool = config

        conexion = _pool.get_connection()
        # Si MySQL se reinicio, la conexion guardada ya no sirve: la reabre
        conexion.ping(reconnect=True, attempts=1)
        return conexion

    except mysql.connector.Error as e:
        print("Error al intentar conectarte con la base de datos: ", e)
        return None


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
