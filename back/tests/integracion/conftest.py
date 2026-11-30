'''
Configuracion de los tests de integracion.

A diferencia de los tests unitarios (que simulan la base), estos corren
contra un MySQL real: crean una base aparte (por defecto "inventario_test")
a partir de db/init.sql y db/seed.sql, y llaman a las rutas con el cliente
de Flask. Asi se prueba el SQL de verdad.

Conexion: usa HOST, USER_DB y PASSWORD_DB del entorno o del .env.
La base de pruebas se puede cambiar con BBDD_TEST.

Si no hay MySQL disponible, los tests de integracion se saltean, salvo que
INTEGRACION_OBLIGATORIA=1 (en la CI), en cuyo caso fallan.
'''
import os
import re
from pathlib import Path

import mysql.connector
import pytest
from dotenv import load_dotenv

load_dotenv()

CARPETA_DB = Path(__file__).resolve().parents[2] / "db"
BASE_TEST = os.getenv("BBDD_TEST", "inventario_test")
CONTRASENIA_PRUEBA = "admin123"

ADMIN = {"email": "admin@example.com", "password": CONTRASENIA_PRUEBA}        # rol ADMINISTRADOR, nodo 1
ESTANDAR = {"email": "tomas.gomez@example.com", "password": CONTRASENIA_PRUEBA}  # rol ESTANDAR, nodo 1


def conectar_servidor():
    '''Conexion al servidor MySQL sin elegir base'''
    return mysql.connector.connect(
        host=os.getenv("HOST"),
        user=os.getenv("USER_DB"),
        password=os.getenv("PASSWORD_DB"),
    )


def conectar_base_de_pruebas():
    '''Conexion directa a la base de pruebas'''
    return mysql.connector.connect(
        host=os.getenv("HOST"),
        user=os.getenv("USER_DB"),
        password=os.getenv("PASSWORD_DB"),
        database=BASE_TEST,
    )


def sentencias_sql(archivo):
    '''
    Lee un script de db/ apuntandolo a la base de pruebas y lo separa
    en sentencias: terminan en ";" al final de una linea, aunque despues
    haya un comentario (ej. "(32, NULL);  -- casco").
    '''
    sql = (CARPETA_DB / archivo).read_text(encoding="utf-8")
    sql = re.sub(
        r"\b(DROP DATABASE IF EXISTS|CREATE DATABASE|USE)\s+inventario\b",
        rf"\1 {BASE_TEST}",
        sql,
    )
    for sentencia in re.split(r";[ \t]*(?:--[^\n]*)?(?:\r?\n|$)", sql):
        lineas_con_codigo = [
            linea for linea in sentencia.splitlines()
            if linea.strip() and not linea.strip().startswith("--")
        ]
        if lineas_con_codigo:
            yield sentencia


def recrear_base():
    '''Borra y vuelve a crear la base de pruebas con init.sql y seed.sql'''
    from utilidades import hasher_config

    conexion = conectar_servidor()
    cursor = conexion.cursor()
    try:
        for archivo in ("init.sql", "seed.sql"):
            for sentencia in sentencias_sql(archivo):
                cursor.execute(sentencia)
        conexion.commit()
    finally:
        cursor.close()
        conexion.close()

    # El seed trae contraseñas de ejemplo ('HASH_ARGON'): se reemplazan por
    # un hash real para poder loguearse en los tests.
    conexion = conectar_base_de_pruebas()
    cursor = conexion.cursor()
    try:
        cursor.execute(
            "UPDATE usuarios SET password_hash = %s WHERE email IN (%s, %s)",
            (hasher_config().hash(CONTRASENIA_PRUEBA), ADMIN["email"], ESTANDAR["email"]),
        )
        conexion.commit()
    finally:
        cursor.close()
        conexion.close()


@pytest.fixture(scope="session", autouse=True)
def base_de_pruebas():
    '''Crea la base de pruebas una vez por corrida y apunta la app a ella'''
    if BASE_TEST == os.getenv("BBDD"):
        pytest.exit(f"BBDD_TEST no puede ser la misma base que BBDD ({BASE_TEST}).")

    try:
        conectar_servidor().close()
    except mysql.connector.Error as error:
        if os.getenv("INTEGRACION_OBLIGATORIA") == "1":
            pytest.fail(f"No hay MySQL para los tests de integracion: {error}")
        pytest.skip(f"Sin MySQL disponible, se saltean los tests de integracion ({error})")

    base_original = os.environ.get("BBDD")
    os.environ["BBDD"] = BASE_TEST
    recrear_base()

    yield

    conexion = conectar_servidor()
    conexion.cursor().execute(f"DROP DATABASE IF EXISTS {BASE_TEST}")
    conexion.close()
    if base_original is None:
        os.environ.pop("BBDD", None)
    else:
        os.environ["BBDD"] = base_original


@pytest.fixture
def base_limpia():
    '''
    Para los tests que modifican datos: recrea la base al terminar,
    asi el siguiente test vuelve a arrancar desde el seed.
    '''
    yield
    recrear_base()


@pytest.fixture
def consultar():
    '''
    Ejecuta SQL directo en la base de pruebas: un SELECT para verificar
    resultados (devuelve las filas) o un UPDATE/DELETE para preparar datos
    (hace commit; usar junto con base_limpia).
    '''
    def ejecutar(consulta, parametros=()):
        conexion = conectar_base_de_pruebas()
        cursor = conexion.cursor(dictionary=True)
        try:
            cursor.execute(consulta, parametros)
            if cursor.with_rows:
                return cursor.fetchall()
            conexion.commit()
            return []
        finally:
            cursor.close()
            conexion.close()

    return ejecutar


def iniciar_sesion(cliente, usuario):
    respuesta = cliente.post("/", json=usuario)
    assert respuesta.status_code == 200, respuesta.get_json()
    return cliente


@pytest.fixture
def admin(cliente):
    '''Cliente logueado de verdad como administrador del nodo 1'''
    return iniciar_sesion(cliente, ADMIN)


@pytest.fixture
def estandar(cliente):
    '''Cliente logueado de verdad como usuario estandar del nodo 1'''
    return iniciar_sesion(cliente, ESTANDAR)
