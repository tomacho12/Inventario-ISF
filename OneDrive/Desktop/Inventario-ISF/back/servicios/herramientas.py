def obtener(cursor):
    """
    Obtiene todos las herramientas registrados junto con la
    información de tipos de herramientas, estados y obras en las que se encuentran
    """
    consulta = """
    SELECT 
    h.id,
     th.tipos,
    h.marca,
    h.modelo,
    h.serie,
    e.estado,
    o.nombre,
    h.comentarios

    FROM herramientas h
    LEFT JOIN tipos_herramientas th ON h.tipos_herramientas_id = th.id
    LEFT JOIN estados e ON h.estados_id = e.id 
    LEFT JOIN obras o ON h.obras_id = o.id;
    """
        
    cursor.execute(consulta)
    datos = cursor.fetchall()
    return datos

def obtener_por_id(cursor, id):
    """
    Obtiene la herramientas atravez del id registrada junto con la
    información de tipos de herramientas, estados y obras en las que se encuentran
    """
    consulta = """
    SELECT 
    h.id,
    th.tipos,
    h.marca,
    h.modelo,
    h.serie,
    e.estado,
    o.nombre,
    h.comentarios

    FROM herramientas h
    LEFT JOIN tipos_herramientas th ON h.tipos_herramientas_id = th.id
    LEFT JOIN estados e ON h.estados_id = e.id 
    LEFT JOIN obras o ON h.obras_id = o.id
    WHERE  h.id = %s;
    """
        
    cursor.execute(consulta, (id,))
    datos = cursor.fetchone()
    return datos

def registrar(cursor, datos):
    consulta = """
    INSERT INTO herramientas 
    (tipos_herramientas_id,
    marca,
    modelo,
    serie,
    fecha_compra,
    valor,
    estados_id,
    obras_id,
    comentarios)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s);
    """
        
    cursor.execute(consulta, 
                (
                datos["tipos_herramientas_id"], 
                datos["marca"], 
                datos["modelo"], 
                datos["serie"], 
                datos["fecha_compra"], 
                datos["valor"],
                datos["estados_id"],
                datos["obras_id"],
                datos["comentarios"]
                )
            )
    
def actualizar(cursor, datos, id):
    consulta = """
    UPDATE herramientas
    SET
    tipos_herramientas_id = %s, 
    marca = %s, 
    modelo = %s, 
    serie = %s, 
    fecha_compra = %s, 
    valor = %s,
    estados_id = %s,
    obras_id = %s,
    comentarios = %s
    WHERE id = %s;
    """
        
    cursor.execute(consulta,(datos["tipos_herramientas_id"], datos["marca"], datos["modelo"], datos["serie"], datos["fecha_compra"], datos["valor"], datos["estados_id"], datos["obras_id"], datos["comentarios"], id ))

def eliminar(cursor, id):
    consulta = """
    DELETE FROM herramientas 
    WHERE id = %s;
    """
        
    cursor.execute(consulta, (id,))    