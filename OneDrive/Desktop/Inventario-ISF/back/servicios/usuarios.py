from flask import request
def obtener(cursor):
    """
    Obtiene todos los datos de la tabala estados
    """
    
    consulta = """
    SELECT 
    *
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
    *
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
    INSERT INTO usuarios (nombre, apellido, telefono, email)
    VALUES (%s, %s,%s,%s);
    """
    
    cursor.execute(consulta, (datos["nombre"],datos["apellido"],datos["telefono"],datos["email"] ))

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
    email = %s
    WHERE id = %s;
    """
        
    cursor.execute(consulta,
                   (datos["nombre"], datos["apellido"], datos["telefono"], datos["email"],
                    id )
                )
    
def eliminar(cursor, id):
    """
    Elimina el recurso seleccionado por medio del id de la tabla estados
    """
    consulta = """
    DELETE FROM usuarios 
    WHERE id = %s;
    """
        
    cursor.execute(consulta, (id,))   

def obtener_por_email(cursor, email):
    """
    Obtiene el recurso seleccionado por medio de su email
    """

    consulta = """
    SELECT id, nombre, apellido, email, password_hash,  rol_id, activo
    FROM usuarios
    WHERE email = %s;
    """

    cursor.execute(consulta, (email, ))
    datos = cursor.fetchone()
    return datos