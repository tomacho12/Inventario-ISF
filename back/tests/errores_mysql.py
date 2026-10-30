'''
Errores de MySQL con el mensaje real que devuelve la base, para usar en los tests.

Se usa el mensaje completo para probar que las funciones de errores.py encuentran
el dato aunque haya otras cosas alrededor (por ejemplo REFERENCES `obras`).
'''
from mysql.connector.errors import IntegrityError

ERROR_CLAVE_FORANEA = IntegrityError(
    msg="Cannot add or update a child row: a foreign key constraint fails "
        "(`inventario`.`herramientas`, CONSTRAINT `herramientas_ibfk_4` "
        "FOREIGN KEY (`obras_id`) REFERENCES `obras` (`id`))",
    errno=1452
)

ERROR_EN_USO = IntegrityError(
    msg="Cannot delete or update a parent row: a foreign key constraint fails "
        "(`inventario`.`herramientas`, CONSTRAINT `herramientas_ibfk_4` "
        "FOREIGN KEY (`obras_id`) REFERENCES `obras` (`id`))",
    errno=1451
)

ERROR_DUPLICADO = IntegrityError(
    msg="Duplicate entry 'TAL-001' for key 'herramientas.serie'",
    errno=1062
)
