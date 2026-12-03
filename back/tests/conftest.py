'''
Configuracion compartida de los tests.
'''
import os
import sys
from datetime import datetime, timedelta, timezone

# Evita que correr los tests modifique los .pyc del repositorio
sys.dont_write_bytecode = True
os.environ.setdefault("SECRET_KEY", "clave-de-prueba-solo-para-tests-automaticos")

import jwt
import pytest
from app import app as aplicacion


def pytest_collection_modifyitems(items):
    '''
    Marca cada test segun su carpeta, para poder correrlos por separado:
        pytest -m unit         -> tests/*.py (base simulada, no necesitan MySQL)
        pytest -m integracion  -> tests/integracion/ (MySQL real)
    '''
    for item in items:
        if "integracion" in item.path.parts:
            item.add_marker(pytest.mark.integracion)
        else:
            item.add_marker(pytest.mark.unit)


class CursorFalso:
    '''
    Imita al cursor de mysql.connector: devuelve "resultado" o lanza "error" al ejecutar.

    Para los listados paginados, la consulta que cuenta registros devuelve
    {"total": total} y la de la pagina devuelve "resultado".
    '''

    def __init__(self, resultado=None, error=None, rowcount=1, total=0):
        self.resultado = resultado
        self.error = error
        self.rowcount = rowcount
        self.total = total
        self.lastrowid = 1
        self.consultas = []

    def execute(self, consulta, parametros=None):
        self.consultas.append((consulta, parametros))
        if self.error is not None:
            raise self.error

    def fetchone(self):
        ultima_consulta = self.consultas[-1][0] if self.consultas else ""
        if "AS consulta_paginada" in ultima_consulta:
            return {"total": self.total}
        return self.resultado

    def fetchall(self):
        return self.resultado if self.resultado is not None else []

    def close(self):
        pass


class ConexionFalsa:
    '''Imita a la conexion de mysql.connector'''

    def __init__(self):
        self.commits = 0
        self.rollbacks = 0

    def commit(self):
        self.commits += 1

    def rollback(self):
        self.rollbacks += 1

    def close(self):
        pass


@pytest.fixture
def cliente():
    '''Cliente de pruebas de Flask: llama a las rutas sin levantar el servidor'''
    aplicacion.config["TESTING"] = True
    return aplicacion.test_client()


@pytest.fixture
def base(monkeypatch):
    '''
    Reemplaza la base de datos en todas las rutas.

    Uso: cursor = base(resultado={...}) o base(error=IntegrityError(...))
    Listados paginados: base(resultado=[...], total=25)
    '''
    def configurar(resultado=None, error=None, rowcount=1, total=0):
        cursor = CursorFalso(resultado, error, rowcount, total)
        conexion = ConexionFalsa()
        abrir_falsa = lambda: (conexion, cursor)
        # conexion_base() la busca en el modulo conexion
        monkeypatch.setattr(sys.modules["conexion"], "abrir_conexion", abrir_falsa)
        for nombre, modulo in list(sys.modules.items()):
            if nombre.startswith("rutas.") and hasattr(modulo, "abrir_conexion"):
                monkeypatch.setattr(modulo, "abrir_conexion", abrir_falsa)
        return cursor

    return configurar


@pytest.fixture
def logueado(cliente):
    '''Agrega al cliente la cookie de un usuario administrador del nodo 1'''
    token = jwt.encode(
        {
            "usuario": {"id": 1, "rol_id": 2, "nodo_id": 1, "activo": True},
            "exp": datetime.now(timezone.utc) + timedelta(hours=1)
        },
        os.environ["SECRET_KEY"],
        algorithm="HS256"
    )
    cliente.set_cookie("token", token)
    return cliente


@pytest.fixture
def logueado_estandar(cliente):
    """Agrega al cliente la cookie de un usuario estandar (no administrador) del nodo 1"""
    token = jwt.encode(
        {
            "usuario": {"id": 2, "rol_id": 1, "nodo_id": 1, "activo": True},
            "exp": datetime.now(timezone.utc) + timedelta(hours=1)
        },
        os.environ["SECRET_KEY"],
        algorithm="HS256"
    )
    cliente.set_cookie("token", token)
    return cliente
