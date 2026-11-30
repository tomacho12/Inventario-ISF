from paginacion import paginar

# Datos de un consumible: los del listado y los que devuelve el alta.
# Si es un elemento de proteccion incluye su talle (None en el resto).
SELECT_CONSUMIBLE = """
        SELECT
            c.id,
            c.nombre,
            c.modelo,
            c.cantidad,
            c.unidad_medida,
            c.comentarios,
            ep.talle,
            c.tipos_consumibles_id,
            tc.tipo AS tipo,
            c.marca_id,
            m.nombre AS marca,
            c.obras_id,
            o.nombre AS obra
        FROM consumibles c
        INNER JOIN tipos_consumibles tc
            ON c.tipos_consumibles_id = tc.id
        LEFT JOIN marca m
            ON c.marca_id = m.id
        LEFT JOIN obras o
            ON c.obras_id = o.id
        LEFT JOIN elementos_proteccion ep
            ON ep.consumible_id = c.id
"""


def obtener(cursor, nodo_id, pagina=1, tipo_id=None, obra_id=None,
            con_stock=False, talle=None, buscar=None):
    """
    Obtiene los consumibles del nodo del usuario, paginados.

    Filtros opcionales:
        tipo_id: solo los consumibles de ese tipo (ej. calzado de seguridad).
        obra_id: solo los consumibles que estan en esa obra.
        con_stock: si es True, excluye los que tienen cantidad 0.
        talle: solo los elementos de proteccion de ese talle.
        buscar: texto que aparece en el nombre, el modelo o la marca.

    Si el consumible es un elemento de proteccion, incluye su talle
    (None en el resto).
    """
    consulta = SELECT_CONSUMIBLE + """
        WHERE c.nodo_id = %s
    """
    parametros = [nodo_id]

    if tipo_id is not None:
        consulta += " AND c.tipos_consumibles_id = %s"
        parametros.append(tipo_id)

    if obra_id is not None:
        consulta += " AND c.obras_id = %s"
        parametros.append(obra_id)

    if con_stock:
        consulta += " AND c.cantidad > 0"

    if talle is not None:
        consulta += " AND ep.talle = %s"
        parametros.append(talle)

    if buscar is not None:
        consulta += " AND (c.nombre LIKE %s OR c.modelo LIKE %s OR m.nombre LIKE %s)"
        patron = f"%{buscar}%"
        parametros.extend([patron, patron, patron])

    consulta += " ORDER BY c.nombre, ep.talle, c.id"

    return paginar(cursor, consulta, parametros, pagina)


def obtener_por_id(cursor, consumible_id, nodo_id):
    """
    Obtiene un consumible del nodo del usuario, o None si no existe en ese nodo.
    """
    cursor.execute(
        SELECT_CONSUMIBLE + " WHERE c.id = %s AND c.nodo_id = %s",
        (consumible_id, nodo_id)
    )
    return cursor.fetchone()


def obtener_tipo(cursor, tipo_id):
    """
    Obtiene un tipo de consumible (con su marca es_proteccion), o None si no existe.
    """
    cursor.execute("SELECT id, tipo, es_proteccion FROM tipos_consumibles WHERE id = %s", (tipo_id,))
    return cursor.fetchone()


def obra_es_del_nodo(cursor, obra_id, nodo_id):
    cursor.execute("SELECT id FROM obras WHERE id = %s AND nodo_id = %s", (obra_id, nodo_id))
    return cursor.fetchone() is not None


def crear(cursor, datos, nodo_id, es_proteccion):
    """
    Crea un consumible en el nodo del usuario y devuelve su id.

    Si el tipo es un elemento de proteccion (es_proteccion), tambien crea su
    fila en elementos_proteccion con el talle (que puede ser None).
    La transaccion (commit o rollback) la maneja la ruta.
    """
    cursor.execute(
        """
        INSERT INTO consumibles (
            tipos_consumibles_id, marca_id, nombre, modelo, cantidad,
            unidad_medida, obras_id, nodo_id, comentarios
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """,
        (
            datos["tipos_consumibles_id"],
            datos.get("marca_id"),
            datos["nombre"],
            datos.get("modelo"),
            datos["cantidad"],
            datos.get("unidad_medida"),
            datos.get("obras_id"),
            nodo_id,
            datos.get("comentarios") or "",
        )
    )
    consumible_id = cursor.lastrowid

    if es_proteccion:
        cursor.execute(
            "INSERT INTO elementos_proteccion (consumible_id, talle) VALUES (%s, %s)",
            (consumible_id, datos.get("talle"))
        )

    return consumible_id
