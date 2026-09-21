def obtener_datos(cursor, filtros):
    """
    Obtiene todos los movimientos registrados junto con la
    información de la herramienta y las obras de origen y destino.
    """
    consulta = """ 
            SELECT 
            m.operacion,
            th.tipos as Herramientas,
            mar.nombre as marca,
            h.modelo,
            h.serie,
            m.fecha,
            o.nombre as Origen,
            ob.nombre as Destino,
            u.nombre as usuario,
            m.motivo,
            m.comentario
            FROM movimientos m
            LEFT JOIN herramientas h ON m.herramientas_id = h.id
            LEFT JOIN usuarios u ON m.colaborador = u.id
            LEFT JOIN tipos_herramientas th ON m.herramientas_id = th.id
            LEFT JOIN obras o ON m.ubicacion_origen = o.id 
            LEFT JOIN obras ob ON m.ubicacion_destino = ob.id
            LEFT JOIN marca mar ON h.marca_id = mar.id
            WHERE 1 = 1
        """
    
    parametros = []
    
    if "herramienta" in filtros:
        consulta += " AND m.herramientas_id = %s "
        parametros.append(filtros["herramienta"])
    
    if "fecha" in filtros:
        consulta += " AND m.fecha = %s "
        parametros.append(filtros["fecha"])
    
    if "origen" in filtros:
        consulta += " AND m.ubicacion_origen = %s"
        parametros.append(filtros["origen"])
    
    if "destino" in filtros:
        consulta += " AND m.ubicacion_destino = %s"
        parametros.append(filtros["destino"])

    if "colaborador" in filtros:
        consulta +=  " AND m.colaborador = %s"
        parametros.append(filtros["colaborador"])
    
    if "motivo" in filtros:
        consulta += " AND m.motivo = %s "
        parametros.append(filtros["motivo"])
    
    cursor.execute(consulta, parametros)
    datos = cursor.fetchall()

    return datos

def obtener_datos_por_id(cursor, id):
    """
    Obtiene el dato especificado mediante el id,  los movimientos registrados junto con la
    información de la herramienta y las obras de origen y destino.
    """
    consulta = """ 
            SELECT 
            m.operacion,
            th.tipos as Herramientas,
            h.marca_id,
            h.modelo,
            h.serie,
            m.fecha,
            o.nombre as Origen,
            ob.nombre as Destino,
            u.nombre as colaborador,
            m.motivo,
            m.comentario
            FROM movimientos m
            LEFT JOIN herramientas h ON m.herramientas_id = h.id
            LEFT JOIN usuarios u ON m.colaborador = u.id
            LEFT JOIN tipos_herramientas th ON m.herramientas_id = th.id
            LEFT JOIN obras o ON m.ubicacion_origen = o.id 
            LEFT JOIN obras ob ON m.ubicacion_destino = ob.id
            WHERE m.id = %s ;
        """

    cursor.execute(consulta, (id,))
    datos = cursor.fetchone()

    return datos

def obtener_opreaciones(cursor:object)->list:
    """
    Obtiene todas las operaciones realizadas

    Pre-condicion:
        - Es necesario que se envie el cursor previamente creado
    Pos-condicion:
        - Devuelve todas las operaciones
    """
    query = """
    SELECT
        m.operacion,
        m.fecha,
        o.nombre as ubicacion_origen,
        ob.nombre as ubicacion_destino,
        u.nombre,
        m.motivo,
        m.comentario,
        COUNT(*) AS cantidad_herramientas
    FROM movimientos m
    INNER JOIN usuarios u ON m.colaborador = u.id
    INNER JOIN obras o ON m.ubicacion_origen = o.id 
    INNER JOIN obras ob ON m.ubicacion_destino = ob.id
    GROUP BY
        m.operacion,
        m.fecha,
        m.ubicacion_origen,
        m.ubicacion_destino,
        u.nombre,
        m.motivo,
        m.comentario
    ORDER BY fecha DESC ;
    """
    cursor.execute(query)
    datos = cursor.fetchall()
    return datos

def obtener_operaciones_por_id(cursor, id):
    """
    Esa funcion queda en espera hasta que se defina la creacion de movimientos y que datos finales va a contener el esquema herramietas
    """
    query =   """
        SELECT
        m.operacion,
        m.fecha,
        o.nombre as ubicacion_origen,
        ob.nombre as ubicacion_destino,
        u.nombre,
        m.motivo,
        m.comentario,
        COUNT(*) AS cantidad_herramientas
    FROM movimientos m
    INNER JOIN usuarios u ON m.colaborador = u.id
    INNER JOIN obras o ON m.ubicacion_origen = o.id 
    INNER JOIN obras ob ON m.ubicacion_destino = ob.id
    GROUP BY
        m.operacion,
        m.fecha,
        m.ubicacion_origen,
        m.ubicacion_destino,
        u.nombre,
        m.motivo,
        m.comentario
    ORDER BY fecha DESC ;
    """

def obtener_resumen(cursor):
    """
    Obtiene los datos que constituyen el resumen del escquema movimientos

    Pre-condicion:
        - Es necesario pasar el cursor previamente creado
    Pos-condicion:
        - Devuelve los datos del resumen 
    """
    query = """
        SELECT 
            COUNT(m.fecha) as total_mes,
            COUNT(m.herramientas_id) as total_herramientas,
            (
                SELECT COUNT(*)
                FROM (
                    SELECT ubicacion_origen AS obra
                    FROM movimientos
                    WHERE MONTH(fecha) = MONTH(CURRENT_DATE())
                    AND YEAR(fecha) = YEAR(CURRENT_DATE())

                    UNION

                    SELECT ubicacion_destino AS obra
                    FROM movimientos
                    WHERE MONTH(fecha) = MONTH(CURRENT_DATE())
                    AND YEAR(fecha) = YEAR(CURRENT_DATE())
                ) AS obras
            ) AS total_obras
        FROM MOVIMIENTOS m
        WHERE MONTH(m.fecha) = MONTH(CURRENT_DATE())
        AND YEAR(m.fecha) = YEAR(CURRENT_DATE());
    """
    cursor.execute(query)
    datos = cursor.fetchone()
    return datos

def insertar_dato(cursor, datos):
    """
    Inserta los datos incializados por el usuario en la tabla movimientos
    """
        
        
    consulta = """
    INSERT INTO movimientos (herramientas_id, fecha, ubicacion_origen, ubicacion_destino, colaborador, motivo, comentario)
    VALUES (%s,%s,%s,%s,%s,%s,%s);
    """

    cursor.execute(consulta, (
                        datos["herramientas_id"],
                        datos["fecha"], 
                        datos["ubicacion_origen"], 
                        datos["ubicacion_destino"], 
                        datos["colaborador"],
                        datos["motivo"], 
                        datos["comentario"]
                        )
                    )    

def actualizar(cursor, datos, id):
    """
    Actualiza los datos insertados por el usuario de la tabla movimientos del id respectivamente indicado
    """
    consulta = """
    UPDATE movimientos
    SET
    herramientas_id = %s,
    fecha = %s,
    ubicacion_origen = %s,
    ubicacion_destino = %s,
    colaborador = %s,
    motivo = %s,
    comentario = %s
    WHERE id = %s;
    """

    cursor.execute(consulta, (
                        datos["herramientas_id"],
                        datos["fecha"], 
                        datos["ubicacion_origen"], 
                        datos["ubicacion_destino"], 
                        datos["colaborador"],
                        datos["motivo"], 
                        datos["comentario"],
                        id
                        )
                    )
        
def eliminar(cursor, id):
    """
    Elimina el dato seleccionado a travez del id de la tabla movimientos 
    """
    consulta = """
                DELETE FROM movimientos 
                WHERE id = %s;
                """
        
    cursor.execute(consulta, (id,))