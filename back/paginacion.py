'''
Paginacion comun para los listados.

Todos los listados paginados responden con la misma forma:
    {
        "datos": [...],             registros de la pagina pedida
        "total_registros": 42,      total con los filtros aplicados
        "pagina": 1,
        "registros_por_pagina": 10
    }
'''

REGISTROS_POR_PAGINA = 10


def leer_pagina(args):
    '''
    Lee el parametro "pagina" de la query (por defecto 1).

    Devuelve (pagina, error): error es un mensaje si el valor no es
    un entero mayor a 0, para responder 400 desde la ruta.
    '''
    valor = args.get("pagina", "1")
    if not str(valor).isdigit() or int(valor) < 1:
        return None, "El parámetro pagina debe ser un entero mayor a 0."
    return int(valor), None


def paginar(cursor, consulta, parametros, pagina, por_pagina=REGISTROS_POR_PAGINA):
    '''
    Ejecuta una consulta paginada.

    Pre-condicion:
        consulta es un SELECT completo (con sus JOIN, WHERE, GROUP BY y
        ORDER BY) sin LIMIT ni punto y coma final.

    Pos-condicion:
        Devuelve un diccionario con los datos de la pagina y el total
        de registros, con la forma descripta arriba.
    '''
    # Se cuenta sobre la consulta entera para que funcione tambien con GROUP BY
    cursor.execute(
        f"SELECT COUNT(*) AS total FROM ({consulta}) AS consulta_paginada",
        parametros
    )
    total_registros = cursor.fetchone()["total"]

    cursor.execute(
        f"{consulta} LIMIT %s OFFSET %s",
        [*parametros, por_pagina, (pagina - 1) * por_pagina]
    )

    return {
        "datos": cursor.fetchall(),
        "total_registros": total_registros,
        "pagina": pagina,
        "registros_por_pagina": por_pagina,
    }
