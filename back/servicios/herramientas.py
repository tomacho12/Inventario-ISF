
from repositorios.herramientas import HerramientaRepositorio



def obtener(cursor, filtros, nodo_id, es_admin=False):
    """Obtiene herramientas aplicando filtros y permisos por nodo."""
    repositorio = HerramientaRepositorio(cursor)
    return repositorio.obtener(filtros, nodo_id, es_admin)


def obtener_por_id(cursor, herramienta_id, nodo_id=None, es_admin=False):
    repositorio = HerramientaRepositorio(cursor)
    return repositorio.obtener_por_id(herramienta_id, nodo_id, es_admin)

def registrar(cursor, datos, nodo_id):
    repositorio = HerramientaRepositorio(cursor)
    repositorio.registrar(datos, nodo_id)

def actualizar(cursor, datos, herramienta_id, nodo_id=None, es_admin=False):
    repositorio = HerramientaRepositorio(cursor)
    repositorio.actualizar(datos, herramienta_id, nodo_id, es_admin)

def actualizar_ubicacion(cursor, ubicacion_destino, herramienta_id):
    repositorio = HerramientaRepositorio(cursor)
    repositorio.actualizar_ubicacion(
        ubicacion_destino,
        herramienta_id
    )

def eliminar(cursor, herramienta_id, nodo_id=None, es_admin=False):
    repositorio = HerramientaRepositorio(cursor)
    repositorio.eliminar(herramienta_id, nodo_id, es_admin)

def obtener_ultimo_serial(cursor, tipo_herramienta_id):
    repositorio = HerramientaRepositorio(cursor)
    return repositorio.obtener_ultimo_serial(tipo_herramienta_id)

def obtener_id_marca(cursor, nombre_marca):
    repositorio = HerramientaRepositorio(cursor)
    return repositorio.obtener_id_marca(nombre_marca)
