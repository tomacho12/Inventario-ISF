
def obtener_para_movimiento(cursor, obra_id, nodo_id):
    """
    Obtiene los consumibles de una obra pertenecientes al nodo
    del usuario, incluyendo su stock actual.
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
            ep.talle,
            tc.tipo AS tipo,
            m.nombre AS marca
        FROM consumibles c
        INNER JOIN tipos_consumibles tc
            ON c.tipos_consumibles_id = tc.id
        LEFT JOIN marca m
            ON c.marca_id = m.id
        LEFT JOIN elementos_proteccion ep
            ON ep.consumible_id = c.id
        WHERE c.obras_id = %s
          AND c.nodo_id = %s
          AND c.cantidad > 0
        ORDER BY c.nombre, ep.talle, c.id
    """

    cursor.execute(consulta, (obra_id, nodo_id))
    return cursor.fetchall()
