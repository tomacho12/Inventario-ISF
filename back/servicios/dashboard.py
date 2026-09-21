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
        from inventario.herramientas
        where estados_id = 1) as Disponibles,
        (select count(*) 
        from inventario.herramientas
        where estados_id = 2) as 'En Obras',
        (select count(*) 
        from inventario.herramientas
        where estados_id = 3) as 'Para Reparar'
    FROM inventario.herramientas where nodo_id = %s;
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
    FROM inventario.obras O
    LEFT JOIN inventario.herramientas H 
        ON H.obras_id = O.id
    where o.nodo_id = %s GROUP BY O.id, O.nombre  limit 3;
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
        - Devuelve una lista con los datos correspondientes a los ultimos 5 movimientos
    """
    query = """
    SELECT 
        TH.TIPOS AS herramientas,
        M.fecha,
        O.ubicacion AS ubicacion_origen,
        OD.ubicacion AS ubicacion_destino,
        U.NOMBRE as usuario
    FROM inventario.movimientos M
    INNER JOIN inventario.tipos_herramientas TH 
        ON M.herramientas_id = TH.ID
    INNER JOIN inventario.obras O 
        ON M.ubicacion_origen = O.ID
    INNER JOIN inventario.obras OD 
        ON M.ubicacion_destino = OD.ID
    INNER JOIN inventario.usuarios U 
        ON M.colaborador = U.ID
    WHERE M.nodo_id = %s LIMIT 5;
    """
    cursor.execute(query, (nodo_id, ))
    datos = cursor.fetchall()
    return datos