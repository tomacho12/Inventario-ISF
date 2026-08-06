def obtener(cursor):
    """
    Obtiene todos los datos de la tabala obras
    """
    
    consulta = """
    SELECT 
    *
    FROM obras
    """

    cursor.execute(consulta)
    datos = cursor.fetchall()
    return datos

def obtener_por_id(cursor, id):
    """
    Obtiene todos los datos de la tabala obras del id especificado 
    """
    
    consulta = """
    SELECT 
    nombre, 
    ubicacion,
    fecha_inicio,
    fecha_fin
    FROM obras
    WHERE id = %s
    """

    cursor.execute(consulta, (id, ))
    dato = cursor.fetchone()
    return dato

def crear(cursor, datos):
    """
    Crea un recurso nuevo con los datos de la request en la tabla obras
    """

    consulta = """
    INSERT INTO obras (nombre, ubicacion, fecha_inicio, fecha_fin)
    VALUES (%s, %s, %s, %s);
    """
    
    cursor.execute(consulta, (datos["nombre"], datos["ubicacion"], datos["fecha_inicio"], datos["fecha_fin"]))

def actualizar(cursor, datos, id):
    """
    Actualiza los datos de la obra seleccionada por medio del id
    """
    consulta = """
    UPDATE obras
    SET
    nombre = %s, 
    ubicacion = %s, 
    fecha_inicio = %s, 
    fecha_fin = %s
    WHERE id = %s;
    """
        
    cursor.execute(consulta,
                   (datos["nombre"],
                    datos["ubicacion"], 
                    datos["fecha_inicio"], 
                    datos["fecha_fin"],  
                    id )
                )
    
def eliminar(cursor, id):
    """
    Elimina el recurso seleccionado por medio del id de la tabla obras
    """
    consulta = """
    DELETE FROM obras 
    WHERE id = %s;
    """
        
    cursor.execute(consulta, (id,))   