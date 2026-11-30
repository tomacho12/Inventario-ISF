from rutas.catalogos import crear_blueprint_catalogo

# Tipos de herramientas (Taladro, Amoladora...)
tipo_herramientas_db = crear_blueprint_catalogo(
    "tipos_herramientas", tabla="tipos_herramientas", campo="tipos"
)
