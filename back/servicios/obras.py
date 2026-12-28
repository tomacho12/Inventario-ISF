def filtro_nodo(nodo_id, es_admin):
    """
    Devuelve la condicion SQL y los parametros para limitar una consulta
    al nodo del usuario. Los administradores no tienen esa restriccion.
    """
    if es_admin:
        return "", ()
    return " AND nodo_id = %s", (nodo_id,)


def obra_es_del_nodo(cursor, obra_id, nodo_id):
    """True si la obra existe y pertenece al nodo."""
    cursor.execute("SELECT id FROM obras WHERE id = %s AND nodo_id = %s", (obra_id, nodo_id))
    return cursor.fetchone() is not None


def obtener(cursor, nodo_id):
    """
    Obtiene las obras del nodo del usuario
    """
    consulta = """
    SELECT id, nombre, ubicacion, fecha_inicio, fecha_fin, nodo_id,
        (SELECT COUNT(*) FROM herramientas h WHERE h.obras_id = obras.id) AS herramientas
    FROM obras
    WHERE nodo_id = %s
    ORDER BY nombre
    """

    cursor.execute(consulta, (nodo_id,))
    return cursor.fetchall()


def obtener_por_id(cursor, id, nodo_id=None, es_admin=False):
    """
    Obtiene una obra por su id. Si el usuario no es administrador,
    solo la encuentra si es de su nodo.
    """
    condicion, parametros = filtro_nodo(nodo_id, es_admin)
    consulta = f"""
    SELECT id, nombre, ubicacion, fecha_inicio, fecha_fin, nodo_id
    FROM obras
    WHERE id = %s{condicion}
    """

    cursor.execute(consulta, (id, *parametros))
    return cursor.fetchone()


def crear(cursor, datos, nodo_id):
    """
    Crea una obra en el nodo del usuario
    """
    consulta = """
    INSERT INTO obras (nombre, ubicacion, fecha_inicio, fecha_fin, nodo_id)
    VALUES (%s, %s, %s, %s, %s)
    """

    cursor.execute(consulta, (
        datos["nombre"],
        datos["ubicacion"],
        datos["fecha_inicio"],
        datos["fecha_fin"],
        nodo_id,
    ))


def actualizar(cursor, datos, id, nodo_id=None, es_admin=False):
    """
    Actualiza los datos de la obra. Si el usuario no es administrador,
    solo puede actualizar obras de su nodo.
    """
    condicion, parametros = filtro_nodo(nodo_id, es_admin)
    consulta = f"""
    UPDATE obras
    SET
        nombre = %s,
        ubicacion = %s,
        fecha_inicio = %s,
        fecha_fin = %s
    WHERE id = %s{condicion}
    """

    cursor.execute(consulta, (
        datos["nombre"],
        datos["ubicacion"],
        datos["fecha_inicio"],
        datos["fecha_fin"],
        id,
        *parametros,
    ))


def eliminar(cursor, id, nodo_id=None, es_admin=False):
    """
    Elimina la obra. Si el usuario no es administrador, solo puede
    eliminar obras de su nodo.
    """
    condicion, parametros = filtro_nodo(nodo_id, es_admin)
    consulta = f"DELETE FROM obras WHERE id = %s{condicion}"

    cursor.execute(consulta, (id, *parametros))
