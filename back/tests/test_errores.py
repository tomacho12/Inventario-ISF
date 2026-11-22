'''Tests de las funciones que arman los mensajes de error de MySQL (errores.py)'''
from mysql.connector.errors import IntegrityError
from errores import mensaje_clave_foranea, mensaje_duplicado, mensaje_registro_en_uso
from errores_mysql import ERROR_CLAVE_FORANEA, ERROR_DUPLICADO, ERROR_EN_USO


def test_clave_foranea_indica_el_campo():
    assert mensaje_clave_foranea(ERROR_CLAVE_FORANEA) == "No existe el valor indicado en obras_id"


def test_registro_en_uso_indica_la_tabla():
    assert mensaje_registro_en_uso(ERROR_EN_USO) == (
        "No se puede eliminar porque tiene registros asociados en la tabla herramientas"
    )


def test_duplicado_indica_el_valor():
    assert mensaje_duplicado(ERROR_DUPLICADO) == "El valor TAL-001 ya existe"


def test_mensajes_genericos_si_mysql_cambia_el_formato():
    error = IntegrityError(msg="mensaje con otro formato", errno=1452)
    assert mensaje_clave_foranea(error) == "Alguno de los parámetros no existe"
    assert mensaje_registro_en_uso(error) == "No se puede eliminar porque tiene registros asociados"
    assert mensaje_duplicado(error) == "El valor ya existe"
