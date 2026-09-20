def obtener_por_email(cursor, email):
    """
    Obtiene el recurso seleccionado por medio de su email
    """

    consulta = """
    SELECT  id, nombre, apellido, email,  rol_id, nodo_id, password_hash, activo
    FROM usuarios
    WHERE email = %s
    """

    cursor.execute(consulta, (email, ))
    datos = cursor.fetchone()
    return datos