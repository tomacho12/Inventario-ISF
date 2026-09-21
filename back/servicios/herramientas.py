
REGISTRO_POR_PAGINA = 10
def obtener(cursor:object, filtros:list[str],nodo_id:int)->list:
    """
    Obtiene todos las herramientas registrados junto con la
    información de tipos de herramientas, estados y obras en las que se encuentran
    """
    from_consulta = """
    FROM herramientas h
    LEFT JOIN tipos_herramientas th ON h.tipos_herramientas_id = th.id
    LEFT JOIN estados e ON h.estados_id = e.id 
    LEFT JOIN marca m ON h.marca_id = m.id
    LEFT JOIN obras o ON h.obras_id = o.id
    WHERE h.nodo_id = %s
    """
    pagina = max(1,int(filtros.get("pagina", 1)))
    offset = (pagina - 1 ) * REGISTRO_POR_PAGINA

    parametros = [nodo_id]
    if "estado" in filtros:
        from_consulta += " AND  h.estados_id = %s"
        parametros.append(filtros["estado"])
    
    if "obra" in filtros:
        from_consulta += " AND  h.obras_id = %s"
        parametros.append(filtros["obra"])  
    
    if "tipoherramienta" in filtros:
        from_consulta += " AND  h.tipos_herramientas_id = %s"
        parametros.append(filtros["tipoherramienta"])  
    
    if "serie" in filtros:
        from_consulta += " AND  h.serie = %s"
        parametros.append(filtros["serie"])  

    if "fechacompra" in filtros:
        from_consulta += " AND  h.fecha_compra = %s"
        parametros.append(filtros["fechacompra"])

    parametros_count = parametros.copy()
    parametros.append(REGISTRO_POR_PAGINA)
    parametros.append(offset)

    consulta_cantidad = """
    SELECT COUNT(*) AS total
    """ + from_consulta

    consulta = f"""
    SELECT
        h.id,
        th.tipos,
        m.nombre AS marca,
        h.modelo,
        h.serie,
        h.fecha_compra,
        e.estado,
        o.nombre AS ubicacion,
        h.comentarios
    {from_consulta}
    ORDER BY h.id
    LIMIT %s OFFSET %s
    """
    cursor.execute(consulta_cantidad,parametros_count)
    total_registros = cursor.fetchone()["total"]

    cursor.execute(consulta, parametros)
    datos = cursor.fetchall()
    return {"datos":datos, "total_registros":total_registros}

def obtener_por_id(cursor, id):
    """
    Obtiene la herramientas atravez del id registrada junto con la
    información de tipos de herramientas, estados y obras en las que se encuentran
    """
    consulta = """
    SELECT 
    h.id,
    th.tipos,
    m.nombre AS marca,
    h.modelo,
    h.serie,
    e.estado,
    o.nombre,
    h.comentarios

    FROM herramientas h
    LEFT JOIN tipos_herramientas th ON h.tipos_herramientas_id = th.id
    LEFT JOIN estados e ON h.estados_id = e.id 
    LEFT JOIN marca m ON h.marca_id = m.id
    LEFT JOIN obras o ON h.obras_id = o.id
    WHERE  h.id = %s;
    """
        
    cursor.execute(consulta, (id,))
    datos = cursor.fetchone()
    return datos

def registrar(cursor:object, datos:dict,nodo_id:int)->None:
    """
    Registra nueva herramienta ingresada por el usuario
    Pre-condicion:
        - Es necesario que se pase el cursor abierto.
        - Es necesario que se le pase datos siendo el conjunto de datos del JSON.
        - nodo_id es enviado por medio del token.
    Pos-condicion:
        - Inserta los datos en la db.
    """
    consulta = """
    INSERT INTO herramientas 
    (tipos_herramientas_id,
    marca_id,
    modelo,
    serie,
    fecha_compra,
    valor,
    estados_id,
    obras_id,
    nodo_id,
    comentarios)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s);
    """
        
    cursor.execute(consulta, 
                (
                datos["tipos_herramientas_id"], 
                datos["marca_id"], 
                datos["modelo"], 
                datos["serie"], 
                datos["fecha_compra"], 
                datos["valor"],
                datos["estados_id"],
                datos["obras_id"],
                nodo_id,
                datos["comentarios"]
                )
            )
    
def actualizar(cursor, datos, id):
    consulta = """
    UPDATE herramientas
    SET
    tipos_herramientas_id = %s, 
    marca_id = %s, 
    modelo = %s, 
    serie = %s, 
    fecha_compra = %s, 
    valor = %s,
    estados_id = %s,
    obras_id = %s,
    comentarios = %s
    WHERE id = %s;
    """
        
    cursor.execute(consulta,(datos["tipos_herramientas_id"], 
                            datos["marca_id"], 
                            datos["modelo"], 
                            datos["serie"], 
                            datos["fecha_compra"], 
                            datos["valor"], 
                            datos["estados_id"], 
                            datos["obras_id"], 
                            datos["comentarios"], 
                            id ))

def actualizar_ubicacion(cursor,ubicacion_destino ,herramientas_id):
    """
    Sirve para actualizar la ubicacion de la herramienta una vez realizado un movimieto entre obras de la misma

    Pre-condicion:
        Es necesario que se envien por parametro
            - El cursor para efectura la consulta
            - La ubicacion de destino en la que se va a encontrar la herramieta
            - El id de la herramienta que vamos a referenciar
    
    Pos-condicion: 
        El servicio actualiza la ubicacion de la herramienta especificada en la tabla herramientas"
    """
    consulta = """
    UPDATE herramientas
    SET
    obras_id = %s
    WHERE id = %s;
    """
        
    cursor.execute(consulta,( ubicacion_destino, herramientas_id))

def eliminar(cursor, id):
    consulta = """
    DELETE FROM herramientas 
    WHERE id = %s;
    """
        
    cursor.execute(consulta, (id,))    

def obtener_ultimo_serial(cursor, id:int)->str:
    """
    Dado el id enivado devuelve ultimo numero de serie correspondiente.
    Pre-condicion:
        - Se debe pasar el id refenecia a tipo_herramineta del esquema herramienta.
        - Se debe pasar el cursor ya creado.
    Pos-condicion:
        - Devuelve el ultimo numero de serie asociado al id que referencia a tipo_herramienta.
    """

    query = """
        SELECT MAX(SERIE) AS ultimo_serial FROM HERRAMIENTAS
        WHERE TIPOS_HERRAMIENTAS_ID = %s;
    """
    cursor.execute(query, (id,))
    dato = cursor.fetchone()

    if dato is None:
        return None
    return dato

def obtener_id_marca(cursor, marca:str):
    """
    Esta funcion busca el id de una marca.
    Pre-condion:
        - Es necesario que se envie por parametro un string
        - Es necesario que se envie por parametro el cursor abierto 
    Pos-condicion:
        - devuelve el id de la marca
    """

    query = """
    SELECT ID FROM MARCA
    WHERE nombre = %s
    """
    cursor.execute(query, (marca, ))
    id_marca = cursor.fetchone()
    return id_marca