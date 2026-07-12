def obtener(cursor):
    """
    Obtiene todos los datos de la tabala tipos_herramientas
    """
    
    consulta = """
    SELECT 
    *
    FROM tipos_herramientas
    """

    cursor.execute(consulta)
    datos = cursor.fetchall()
    return datos

def obtener_por_id(cursor, id):
    """
    Obtiene todos los datos de la tabala tipos_herramientas del id especificado 
    """
    
    consulta = """
    SELECT 
    *
    FROM tipos_herramientas
    WHERE id = %s
    """

    cursor.execute(consulta, (id, ))
    dato = cursor.fetchone()
    return dato

def crear(cursor, datos):
    """
    Crea un recurso nuevo con los datos de la request en la tabla tipos_herramientas
    """

    consulta = """
    INSERT INTO tipos_herramientas (tipos)
    VALUES (%s);
    """
    
    cursor.execute(consulta, (datos["tipos"], ))

def actualizar(cursor, datos, id):
    """
    Actualiza los datos de los tipos_herramientas  seleccionada por medio del id
    """
    consulta = """
    UPDATE tipos_herramientas
    SET
    tipos = %s
    WHERE id = %s;
    """
        
    cursor.execute(consulta,
                   (datos["tipos"],
                    id )
                )
    
def eliminar(cursor, id):
    """
    Elimina el recurso seleccionado por medio del id de la tabla tipos_herramientas
    """
    consulta = """
    DELETE FROM tipos_herramientas 
    WHERE id = %s;
    """
        
    cursor.execute(consulta, (id,))   