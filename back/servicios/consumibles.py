from paginacion import paginar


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

    if talle is not None:
        consulta += " AND ep.talle = %s"
        parametros.append(talle)

    if buscar is not None:
        consulta += " AND (c.nombre LIKE %s OR c.modelo LIKE %s OR m.nombre LIKE %s)"
        patron = f"%{buscar}%"
        parametros.extend([patron, patron, patron])

    consulta += " ORDER BY c.nombre, ep.talle, c.id"

    return paginar(cursor, consulta, parametros, pagina)
