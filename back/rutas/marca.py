from rutas.catalogos import crear_blueprint_catalogo

# Marcas de herramientas y consumibles. No tiene ruta de borrado.
marca_db = crear_blueprint_catalogo("marca", tabla="marca", campo="nombre", con_eliminar=False)
