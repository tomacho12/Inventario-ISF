def obtener(cursor):
    """
    Obtiene todos los datos de la tabala estados
    """
    
    consulta = """
    SELECT 
    *
    FROM marca;
    """
    cursor.execute(consulta)
    datos = cursor.fetchall()
    return datos

def obtener_por_id(cursor, id):
    """
    Obtiene el dato correspondiente al id ingresado
    """
    consulta = """
    SELECT 
    *
    FROM marca WHERE id = %s;
    """
    cursor.execute(consulta, (id, ))
    datos = cursor.fetchone()
    return datos

def registrar(cursor, datos):
    consulta = """
    INSERT INTO marca 
    (nombre)
    VALUES (%s);
    """ 
    cursor.execute(consulta, (datos["nombre"], ))

def actualizar(cursor, datos, id):
    consulta = """
    UPDATE marca
    SET
    nombre = %s
    WHERE id = %s;
    """
    cursor.execute(consulta,(datos["nombre"], id ))
