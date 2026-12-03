'''
Usuarios. La gestion (listar todos, crear, editar, desactivar) es solo para
administradores; ver rutas/usuarios.py.
'''

CAMPOS_PUBLICOS = """
    u.id, u.nombre, u.apellido, u.telefono, u.email,
    u.rol_id, r.rol, u.nodo_id, n.nombre AS nodo, u.activo
"""

DESDE = """
    FROM usuarios u
    JOIN roles r ON r.id = u.rol_id
    JOIN nodos n ON n.id = u.nodo_id
"""


def obtener(cursor):
    """Todos los usuarios, con su rol y su nodo (sin la contraseña)."""
    cursor.execute(f"SELECT {CAMPOS_PUBLICOS} {DESDE} ORDER BY u.activo DESC, u.nombre, u.apellido")
    return cursor.fetchall()


def obtener_por_id(cursor, id):
    cursor.execute(f"SELECT {CAMPOS_PUBLICOS} {DESDE} WHERE u.id = %s", (id,))
    return cursor.fetchone()


def obtener_por_id_loguado(cursor, id, nodo_trabajo_id):
    """
    Los datos del usuario logueado, mas el nodo en el que esta trabajando
    (nodo_trabajo_id y nodo_trabajo): el suyo, o el que eligio si es administrador.
    """
    usuario = obtener_por_id(cursor, id)
    if usuario is None:
        return None
    nodo = obtener_nodo_activo(cursor, nodo_trabajo_id)
    usuario["nodo_trabajo_id"] = nodo_trabajo_id
    usuario["nodo_trabajo"] = nodo["nombre"] if nodo else None
    return usuario


def obtener_nodo_activo(cursor, nodo_id):
    """El nodo (id y nombre) si existe y esta activo; si no, None."""
    cursor.execute("SELECT id, nombre FROM nodos WHERE id = %s AND activo", (nodo_id,))
    return cursor.fetchone()


def obtener_colaboradores(cursor, nodo_id):
    """
    Usuarios activos del nodo, solo id y nombre: para los filtros por
    colaborador (sin email ni telefono).
    """
    cursor.execute("""
        SELECT id, nombre, apellido
        FROM usuarios
        WHERE nodo_id = %s AND activo
        ORDER BY nombre, apellido
    """, (nodo_id,))
    return cursor.fetchall()


def obtener_opciones(cursor):
    """Roles y nodos, para el formulario de usuarios."""
    cursor.execute("SELECT id, rol FROM roles ORDER BY id")
    roles = cursor.fetchall()
    cursor.execute("SELECT id, nombre FROM nodos WHERE activo ORDER BY nombre")
    nodos = cursor.fetchall()
    return {"roles": roles, "nodos": nodos}


def crear(cursor, datos, password_hash):
    cursor.execute("""
        INSERT INTO usuarios (nombre, apellido, telefono, email, password_hash, rol_id, nodo_id, activo)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        datos["nombre"], datos["apellido"], datos.get("telefono"), datos["email"],
        password_hash, datos["rol_id"], datos["nodo_id"], datos.get("activo", True),
    ))
    return cursor.lastrowid


def actualizar(cursor, id, datos, password_hash=None):
    """
    Actualiza los datos del usuario. La contraseña solo cambia si viene
    password_hash (si no, queda la que tenia).
    """
    cursor.execute("""
        UPDATE usuarios
        SET nombre = %s, apellido = %s, telefono = %s, email = %s,
            rol_id = %s, nodo_id = %s, activo = %s
        WHERE id = %s
    """, (
        datos["nombre"], datos["apellido"], datos.get("telefono"), datos["email"],
        datos["rol_id"], datos["nodo_id"], datos["activo"], id,
    ))
    if password_hash is not None:
        cursor.execute("UPDATE usuarios SET password_hash = %s WHERE id = %s", (password_hash, id))
