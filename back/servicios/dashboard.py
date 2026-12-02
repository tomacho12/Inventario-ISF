def obtener_resumen(cursor:object,nodo_id:int)->list:
    """
    Obtiene los datos para las tarjetas y el grafico del dashboard

    Pre-condicion:
        - Es necesario que se envie el cursor abierto
    Pos-condicion:
        - Devuelve una lista con los datos de la db
    """

    query = """
    SELECT 
        count(*) as 'Total Herramientas', 
        (select count(*) 
        from herramientas
        where estados_id = 1) as Disponibles,
        (select count(*) 
        from herramientas
        where estados_id = 2) as 'En Obras',
        (select count(*) 
        from herramientas
        where estados_id = 3) as 'Para Reparar'
    FROM herramientas where nodo_id = %s;
    """

    cursor.execute(query, ((nodo_id), ))
    datos = cursor.fetchone()
    return datos

def obtener_previsualizacion_obras(cursor:object,nodo_id:int)->list:
    """
    Obtiene solo las primaras 4 obras 

    Pre-condicion:
        - Es necesario que se envie el cursor abierto
    Pos-condicion:
        - Devuelve un listado con las primeras 4 obras registradas
    """
    query = """ 
    SELECT 
        O.nombre AS 'Obra',
        count(H.id) AS total
    FROM obras O
    LEFT JOIN herramientas H 
        ON H.obras_id = O.id
    where O.nodo_id = %s GROUP BY O.id, O.nombre  limit 3;
    """
    cursor.execute(query, (nodo_id, ))
    datos = cursor.fetchall()
    return datos

def obtener_ultimos_movimientos(cursor:object, nodo_id:int)->list:
    """
    Obtiene los ultimos 5 movimientos de la tabla
    Pre-condicion:
        - Es necesario que se envie el cursor previamente creado
    Pos-condicion:
        - Devuelve una lista con los ultimos 5 movimientos del nodo (el mas reciente primero),
          con el tipo de cada herramienta y el nombre de las obras de origen y destino
    """
    query = """
    SELECT
        th.tipos AS herramientas,
        m.fecha,
        o.nombre AS ubicacion_origen,
        od.nombre AS ubicacion_destino,
        u.nombre AS usuario
    FROM movimientos m
    INNER JOIN movimientos_herramientas mh
        ON mh.movimiento_id = m.id
    INNER JOIN herramientas h
        ON mh.herramienta_id = h.id
    INNER JOIN tipos_herramientas th
        ON h.tipos_herramientas_id = th.id
    -- LEFT JOIN: los ingresos no tienen origen y las devoluciones no tienen destino
    LEFT JOIN obras o
        ON m.ubicacion_origen = o.id
    LEFT JOIN obras od
        ON m.ubicacion_destino = od.id
    INNER JOIN usuarios u
        ON m.colaborador = u.id
    WHERE m.nodo_id = %s
    ORDER BY m.fecha DESC, m.id DESC, mh.id DESC
    LIMIT 5
    """
    cursor.execute(query, (nodo_id, ))
    datos = cursor.fetchall()
    return datos