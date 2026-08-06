def obtener(cursor):
    """
    Obtiene todos los datos de la tabala estados
    """
    
    consulta = """
    SELECT 
    *
    FROM estados
    """

    cursor.execute(consulta)
    datos = cursor.fetchall()
    return datos

def obtener_por_id(cursor, id):
    """
    Obtiene todos los datos de la tabala estados del id especificado 
    """
    
    consulta = """
    SELECT 
    estado
    FROM estados
    WHERE id = %s
    """

    cursor.execute(consulta, (id, ))
    dato = cursor.fetchone()
    return dato

def crear(cursor, datos):
    """
    Crea un recurso nuevo con los datos de la request en la tabla estados
    """

    consulta = """
    INSERT INTO estados (estado)
    VALUES (%s);
    """
    
    cursor.execute(consulta, (datos["estado"], ))

def actualizar(cursor, datos, id):
    """
    Actualiza los datos de los estados seleccionada por medio del id
    """
    consulta = """
    UPDATE estados
    SET
    estado = %s
    WHERE id = %s;
    """
        
    cursor.execute(consulta,
                   (datos["estado"],
                    id )
                )
    
def eliminar(cursor, id):
    """
    Elimina el recurso seleccionado por medio del id de la tabla estados
    """
    consulta = """
    DELETE FROM estados 
    WHERE id = %s;
    """
        
    cursor.execute(consulta, (id,))   