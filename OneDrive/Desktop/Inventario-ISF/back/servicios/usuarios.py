

def obtener(cursor):
    """
    Obtiene todos los datos de la tabala estados
    """
    
    consulta = """
    SELECT 
    id, nombre, apellido, telefono, email, rol_id, activo
    FROM usuarios;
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
    id, nombre, apellido, telefono, email, rol_id, activo
    FROM usuarios
    WHERE id = %s;
    """

    cursor.execute(consulta, (id, ))
    dato = cursor.fetchone()
    return dato

def crear(cursor, datos):
    """
    Crea un recurso nuevo con los datos de la request en la tabla estados
    """

    consulta = """
    INSERT INTO usuarios (nombre, apellido, telefono, email, password_hash, rol_id, activo)
    VALUES (%s,%s,%s,%s,%s,%s,%s);
    """
    
    cursor.execute(consulta, (datos["nombre"],datos["apellido"],datos["telefono"],datos["email"],datos["password_hash"],datos["rol_id"],datos["activo"] ))

def actualizar(cursor, datos, id):
    """
    Actualiza los datos de los estados seleccionada por medio del id
    """
    consulta = """
    UPDATE usuarios
    SET
    nombre = %s, 
    apellido = %s, 
    telefono = %s,
    email = %s,
    rol_id = %s,
    activo = %s
    WHERE id = %s;
    """
        
    cursor.execute(consulta,
                   (datos["nombre"],datos["apellido"],datos["telefono"],datos["email"],datos["rol_id"],datos["activo"],
                    id )
                )
    
def eliminar(cursor, id):
    """
    Elimina el recurso seleccionado por medio del id de la tabla estados
    """
    consulta = """
    UPDATE  usuarios 
    SET 
    activo = 0
    WHERE id = %s
    """
        
    cursor.execute(consulta, (id,))   

def obtener_por_email(cursor, email):
    """
    Obtiene el recurso seleccionado por medio de su email
    """

    consulta = """
    SELECT id, nombre, apellido, email, password_hash,  rol_id, activo
    FROM usuarios
    WHERE email = %s
    """

    cursor.execute(consulta, (email, ))
    datos = cursor.fetchone()
    return datos