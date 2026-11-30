'''
Consultas comunes para los catalogos: tablas con un id y un solo campo de
texto (estados, tipos_herramientas, marca).

"tabla" y "campo" vienen siempre del codigo (rutas/catalogos.py), nunca de la
request, por eso se pueden poner en la consulta con f-string.
'''


def obtener(cursor, tabla, campo):
    cursor.execute(f"SELECT id, {campo} FROM {tabla} ORDER BY id")
    return cursor.fetchall()


def obtener_por_id(cursor, tabla, campo, id):
    cursor.execute(f"SELECT id, {campo} FROM {tabla} WHERE id = %s", (id,))
    return cursor.fetchone()


def crear(cursor, tabla, campo, valor):
    cursor.execute(f"INSERT INTO {tabla} ({campo}) VALUES (%s)", (valor,))


def actualizar(cursor, tabla, campo, id, valor):
    cursor.execute(f"UPDATE {tabla} SET {campo} = %s WHERE id = %s", (valor, id))


def eliminar(cursor, tabla, id):
    cursor.execute(f"DELETE FROM {tabla} WHERE id = %s", (id,))
