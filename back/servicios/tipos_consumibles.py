def obtener(cursor):
    """
    Obtiene todos los tipos de consumibles
    """
    cursor.execute("SELECT id, tipo, es_proteccion FROM tipos_consumibles ORDER BY tipo")
    return cursor.fetchall()
