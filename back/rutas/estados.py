from rutas.catalogos import crear_blueprint_catalogo

# Estados de las herramientas (Disponible, En Obra, En Reparacion...)
estados_db = crear_blueprint_catalogo("estados", tabla="estados", campo="estado")
