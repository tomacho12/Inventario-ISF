REGISTRO_POR_PAGINA = 3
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

def obtener_operaciones(cursor: object, filtros: dict, nodo_id: int) -> list:
    """
    Obtiene las operaciones realizadas correspondientes al nodo,
    aplicando los filtros y la paginación recibida.

    Pre-condicion:
        - Es necesario que se envie el cursor previamente creado.
        - Es necesario que se envie el nodo_id.

    Pos-condicion:
        - Devuelve las operaciones correspondientes al nodo,
          filtros y página solicitados.
    """

    query = """
    SELECT
        m.operacion,
        m.fecha,
        o.nombre AS ubicacion_origen,
        ob.nombre AS ubicacion_destino,
        u.nombre,
        m.motivo,
        m.comentario,
        COUNT(*) AS cantidad_herramientas
    FROM movimientos m
    INNER JOIN usuarios u ON m.colaborador = u.id
    LEFT JOIN obras o ON m.ubicacion_origen = o.id
    LEFT JOIN obras ob ON m.ubicacion_destino = ob.id
    WHERE m.nodo_id = %s
    """
    print( filtros.get("ubicacion_destino"))
    parametros = [nodo_id]

    if filtros.get("colaborador"):
        query += " AND m.colaborador = %s"
        parametros.append(filtros["colaborador"])

    if filtros.get("ubicacion_origen"):
        query += " AND m.ubicacion_origen = %s"
        parametros.append(filtros["ubicacion_origen"])

    if filtros.get("ubicacion_destino"):
        query += " AND m.ubicacion_destino = %s"
        parametros.append(filtros["ubicacion_destino"])

    if filtros.get("operacion"):
        query += " AND m.operacion LIKE %s"
        parametros.append(f"%{filtros['operacion']}%")

    pagina = int(filtros.get("pagina", 1))
    offset = (pagina - 1) * REGISTRO_POR_PAGINA

    query += """
    GROUP BY
        m.operacion,
        m.fecha,
        m.ubicacion_origen,
        m.ubicacion_destino,
        u.nombre,
        m.motivo,
        m.comentario
    ORDER BY m.fecha DESC
    LIMIT %s OFFSET %s;
    """

    parametros.extend([REGISTRO_POR_PAGINA, offset])

    cursor.execute(query, parametros)
    datos = cursor.fetchall()

    return datos

def obtener_operaciones_por_id(cursor:object, id:int)->list:
    """
    Esa funcion queda en espera hasta que se defina la creacion de movimientos y que datos finales va a contener el esquema herramietas
    """
    query =   """
    SELECT h.id, th.tipos as herramienta, mar.nombre as marca, h.modelo, h.serie FROM movimientos m
    INNER JOIN herramientas h ON m.herramientas_id = h.id
    INNER JOIN tipos_herramientas th ON h.tipos_herramientas_id = th.id
    INNER JOIN marca mar ON h.marca_id = mar.id
    WHERE OPERACION = %s;
    """
    cursor.execute(query, (id,))
    datos = cursor.fetchall()
    return datos

def obtener_resumen(cursor:object, nodo_id:int)->list:
    """
    Obtiene los datos que constituyen el resumen del esquema movimientos.
    cantidad de movimientos
    herramientas trasladadas
    cantidad de obras

    Pre-condicion:
        - Es necesario pasar el cursor previamente creado
    Pos-condicion:
        - Devuelve los datos del resumen 
    """
    query = """
        SELECT 
            DISTINCT(SELECT count(distinct operacion) as total_mes FROM inventario.movimientos
            where nodo_id = 1) as total_mes,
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
        WHERE MONTH(m.fecha) = MONTH(CURRENT_DATE()) and m.nodo_id = %s
        AND YEAR(m.fecha) = YEAR(CURRENT_DATE());
    """
    cursor.execute(query, (nodo_id, ))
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

def registrar_operacion(
    cursor,
    datos: dict,
    usuario_id: int,
    nodo_id: int
) -> int:
    """
    Registra una operación con varias herramientas.

    Todos los movimientos comparten el mismo identificador de operación.
    La transacción se administra desde la ruta.
    """

    origen = datos["ubicacion_origen"]
    destino = datos["ubicacion_destino"]
    herramientas = datos["elementos"]

    # Verifica que origen y destino pertenezcan al nodo del usuario.
    consulta_obras = """
        SELECT id
        FROM obras
        WHERE id IN (%s, %s)
          AND nodo_id = %s
    """
    cursor.execute(consulta_obras, (origen, destino, nodo_id))
    obras_validas = cursor.fetchall()

    if len(obras_validas) != 2:
        raise ValueError("El origen o el destino no pertenecen a tu nodo.")

    # Verifica que todas las herramientas estén en la obra de origen
    # y pertenezcan al nodo del usuario.
    placeholders = ", ".join(["%s"] * len(herramientas))

    consulta_herramientas = f"""
        SELECT id
        FROM herramientas
        WHERE id IN ({placeholders})
          AND obras_id = %s
          AND nodo_id = %s
        FOR UPDATE
    """

    parametros = [
        *herramientas,
        origen,
        nodo_id
    ]

    cursor.execute(consulta_herramientas, parametros)
    herramientas_validas = cursor.fetchall()

    if len(herramientas_validas) != len(herramientas):
        raise ValueError(
            "Alguna herramienta no pertenece a la obra de origen "
            "o no está disponible en tu nodo."
        )

    # Inserta el primer movimiento para obtener un ID único.
    consulta_insertar = """
        INSERT INTO movimientos (
            operacion,
            herramientas_id,
            fecha,
            ubicacion_origen,
            ubicacion_destino,
            colaborador,
            nodo_id,
            motivo,
            comentario
        )
        VALUES (%s, %s, CURRENT_DATE(), %s, %s, %s, %s, %s, %s)
    """

    comentario = datos.get("comentario") or ""
    motivo = datos["motivo"]

    cursor.execute(
        consulta_insertar,
        (
            0,
            herramientas[0],
            origen,
            destino,
            usuario_id,
            nodo_id,
            motivo,
            comentario
        )
    )

    id_operacion = cursor.lastrowid

    # El ID del primer registro pasa a ser el ID compartido de la operación.
    cursor.execute(
        """
        UPDATE movimientos
        SET operacion = %s
        WHERE id = %s
        """,
        (id_operacion, id_operacion)
    )

    # Registra los demás elementos de la misma operación.
    for id_herramienta in herramientas[1:]:
        cursor.execute(
            consulta_insertar,
            (
                id_operacion,
                id_herramienta,
                origen,
                destino,
                usuario_id,
                nodo_id,
                motivo,
                comentario
            )
        )

    # Actualiza la ubicación de todas las herramientas.
    cursor.execute(
        f"""
        UPDATE herramientas
        SET obras_id = %s
        WHERE id IN ({placeholders})
          AND obras_id = %s
          AND nodo_id = %s
        """,
        [
            destino,
            *herramientas,
            origen,
            nodo_id
        ]
    )

    if cursor.rowcount != len(herramientas):
        raise ValueError(
            "No se pudieron actualizar todas las herramientas."
        )

    return id_operacion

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