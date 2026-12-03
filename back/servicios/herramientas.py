
from repositorios.herramientas import HerramientaRepositorio


def obtener(cursor, filtros, nodo_id, pagina=1):
    repositorio = HerramientaRepositorio(cursor)
    return repositorio.obtener(filtros, nodo_id, pagina)

def obtener_por_id(cursor, herramienta_id, nodo_id=None, es_admin=False):
    repositorio = HerramientaRepositorio(cursor)
    return repositorio.obtener_por_id(herramienta_id, nodo_id, es_admin)

def registrar(cursor, datos, nodo_id):
    repositorio = HerramientaRepositorio(cursor)
    repositorio.registrar(datos, nodo_id)

def actualizar(cursor, datos, herramienta_id, nodo_id=None, es_admin=False):
    repositorio = HerramientaRepositorio(cursor)
    repositorio.actualizar(datos, herramienta_id, nodo_id, es_admin)

def eliminar(cursor, herramienta_id, nodo_id=None, es_admin=False):
    repositorio = HerramientaRepositorio(cursor)
    repositorio.eliminar(herramienta_id, nodo_id, es_admin)

def obtener_ultimo_serial(cursor, tipo_herramienta_id):
    repositorio = HerramientaRepositorio(cursor)
    return repositorio.obtener_ultimo_serial(tipo_herramienta_id)


def tiene_movimientos_ademas_del_ingreso(cursor, herramienta_id):
    return HerramientaRepositorio(cursor).tiene_movimientos_ademas_del_ingreso(herramienta_id)


def borrar_ingreso(cursor, herramienta_id):
    HerramientaRepositorio(cursor).borrar_ingreso(herramienta_id)
