
def obtener_para_movimiento(cursor, obra_id, nodo_id):
    """
    Obtiene los consumibles de una obra pertenecientes al nodo
    del usuario, incluyendo su stock actual.
    """
    consulta = """
        SELECT
            c.id,
            c.nombre,
            c.modelo,
            c.cantidad,
            c.unidad_medida,
            tc.tipo AS tipo,
            m.nombre AS marca
        FROM consumibles c
        INNER JOIN tipos_consumibles tc
            ON c.tipos_consumibles_id = tc.id
        LEFT JOIN marca m
            ON c.marca_id = m.id
        WHERE c.obras_id = %s
          AND c.nodo_id = %s
          AND c.cantidad > 0
        ORDER BY c.nombre, c.id
    """

    cursor.execute(consulta, (obra_id, nodo_id))
    return cursor.fetchall()
