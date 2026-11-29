def obtener(cursor, nodo_id, tipo_id=None, obra_id=None, con_stock=False):
    """
    Obtiene los consumibles del nodo del usuario.

    Filtros opcionales:
        tipo_id: solo los consumibles de ese tipo (ej. calzado de seguridad).
        obra_id: solo los consumibles que estan en esa obra.
        con_stock: si es True, excluye los que tienen cantidad 0.

    Si el consumible es un elemento de proteccion, incluye su talle
    (None en el resto).
    """
    consulta = """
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

    consulta += " ORDER BY c.nombre, ep.talle, c.id"

    cursor.execute(consulta, parametros)
    return cursor.fetchall()
