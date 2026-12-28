'''
Movimientos: cada uno es un traslado (fecha, origen, destino, quien, motivo).

Lo que viaja en cada movimiento se guarda aparte:
    movimientos_herramientas   una fila por herramienta (se mueve entera)
    movimientos_consumibles    una fila por consumible, con la cantidad

'''
from paginacion import paginar
from servicios import consumibles as consumibles_service

# Movimientos por pagina en la vista (se muestran como tarjetas)
MOVIMIENTOS_POR_PAGINA = 3


def obtener_movimientos(cursor, filtros, nodo_id, pagina=1):
    """
    Lista los movimientos del nodo, del mas reciente al mas viejo, con
    cuantas herramientas y cuantos consumibles viajaron en cada uno.

    Filtros opcionales: colaborador, ubicacion_origen, ubicacion_destino
    y numero (parte del numero de movimiento).
    """
    consulta = """
    SELECT
        m.id,
        m.fecha,
        o.nombre AS ubicacion_origen,
        od.nombre AS ubicacion_destino,
        u.nombre,
        m.motivo,
        m.comentario,
        eb.estado AS estado_baja,
        (SELECT COUNT(*) FROM movimientos_herramientas mh WHERE mh.movimiento_id = m.id) AS cantidad_herramientas,
        (SELECT COUNT(*) FROM movimientos_consumibles mc WHERE mc.movimiento_id = m.id) AS cantidad_consumibles
    FROM movimientos m
    LEFT JOIN usuarios u ON m.colaborador = u.id
    LEFT JOIN obras o ON m.ubicacion_origen = o.id
    LEFT JOIN obras od ON m.ubicacion_destino = od.id
    LEFT JOIN estados eb ON m.estado_baja_id = eb.id
    WHERE m.nodo_id = %s
    """
    parametros = [nodo_id]

    for filtro, columna in (
        ("colaborador", "m.colaborador"),
        ("ubicacion_origen", "m.ubicacion_origen"),
        ("ubicacion_destino", "m.ubicacion_destino"),
    ):
        if filtros.get(filtro):
            consulta += f" AND {columna} = %s"
            parametros.append(filtros[filtro])

    if filtros.get("numero"):
        consulta += " AND CAST(m.id AS CHAR) LIKE %s"
        parametros.append(f"%{filtros['numero']}%")

    consulta += " ORDER BY m.fecha DESC, m.id DESC"

    return paginar(cursor, consulta, parametros, pagina, MOVIMIENTOS_POR_PAGINA)


def obtener_detalle(cursor, movimiento_id, nodo_id):
    """
    Devuelve lo que viajo en un movimiento del nodo:
        {"herramientas": [...], "consumibles": [...]}
    o None si el movimiento no existe en ese nodo.
    """
    cursor.execute(
        "SELECT id FROM movimientos WHERE id = %s AND nodo_id = %s",
        (movimiento_id, nodo_id)
    )
    if cursor.fetchone() is None:
        return None

    cursor.execute("""
        SELECT h.id, th.tipos AS herramienta, mar.nombre AS marca, h.modelo, h.serie
        FROM movimientos_herramientas mh
        JOIN herramientas h ON h.id = mh.herramienta_id
        JOIN tipos_herramientas th ON th.id = h.tipos_herramientas_id
        LEFT JOIN marca mar ON mar.id = h.marca_id
        WHERE mh.movimiento_id = %s
        ORDER BY h.id
    """, (movimiento_id,))
    herramientas = cursor.fetchall()

    cursor.execute("""
        SELECT c.id, c.nombre, tc.tipo, mar.nombre AS marca, c.modelo, ep.talle,
               mc.cantidad, c.unidad_medida
        FROM movimientos_consumibles mc
        JOIN consumibles c ON c.id = mc.consumible_id
        JOIN tipos_consumibles tc ON tc.id = c.tipos_consumibles_id
        LEFT JOIN marca mar ON mar.id = c.marca_id
        LEFT JOIN elementos_proteccion ep ON ep.consumible_id = c.id
        WHERE mc.movimiento_id = %s
        ORDER BY c.nombre, ep.talle
    """, (movimiento_id,))
    consumibles = cursor.fetchall()

    return {"herramientas": herramientas, "consumibles": consumibles}


def obtener_resumen(cursor, nodo_id):
    """
    Resumen del mes actual de los movimientos del nodo:
        total_mes: cantidad de movimientos
        total_herramientas: herramientas trasladadas
        total_obras: obras distintas involucradas (origen o destino)
    """
    # Rango de fechas (y no YEAR()/MONTH()) para que MySQL use el indice (nodo_id, fecha)
    del_mes_y_nodo = """
        nodo_id = %s
        AND fecha >= (CURRENT_DATE() - INTERVAL (DAY(CURRENT_DATE()) - 1) DAY)
        AND fecha < (CURRENT_DATE() - INTERVAL (DAY(CURRENT_DATE()) - 1) DAY) + INTERVAL 1 MONTH
    """
    cursor.execute(f"""
        SELECT
            (SELECT COUNT(*) FROM movimientos WHERE {del_mes_y_nodo}) AS total_mes,
            (
                SELECT COUNT(*)
                FROM movimientos_herramientas mh
                JOIN movimientos m ON m.id = mh.movimiento_id
                WHERE m.nodo_id = %s
                  AND m.fecha >= (CURRENT_DATE() - INTERVAL (DAY(CURRENT_DATE()) - 1) DAY)
                  AND m.fecha < (CURRENT_DATE() - INTERVAL (DAY(CURRENT_DATE()) - 1) DAY) + INTERVAL 1 MONTH
            ) AS total_herramientas,
            (
                SELECT COUNT(DISTINCT obra)
                FROM (
                    SELECT ubicacion_origen AS obra FROM movimientos WHERE {del_mes_y_nodo}
                    UNION
                    SELECT ubicacion_destino AS obra FROM movimientos WHERE {del_mes_y_nodo}
                ) AS obras
                WHERE obra IS NOT NULL
            ) AS total_obras
    """, (nodo_id, nodo_id, nodo_id, nodo_id))
    return cursor.fetchone()


def _en(ids):
    return ", ".join(["%s"] * len(ids))


def _verificar_herramientas(cursor, ids, origen, nodo_id):
    """Bloquea las herramientas y verifica que esten en el origen del nodo"""
    cursor.execute(f"""
        SELECT id FROM herramientas
        WHERE id IN ({_en(ids)}) AND obras_id = %s AND nodo_id = %s
        FOR UPDATE
    """, [*ids, origen, nodo_id])
    if len(cursor.fetchall()) != len(ids):
        raise ValueError(
            "Alguna herramienta no pertenece a la obra de origen "
            "o no está disponible en tu nodo."
        )


def _verificar_consumibles(cursor, pedidos, origen, nodo_id):
    """
    Bloquea las filas de stock del origen y verifica que alcance la cantidad.
    Devuelve {id: fila} con los datos de cada consumible.
    """
    ids = [id_consumible for id_consumible, _ in pedidos]
    cursor.execute(f"""
        SELECT c.*, ep.talle, ep.consumible_id IS NOT NULL AS es_proteccion
        FROM consumibles c
        LEFT JOIN elementos_proteccion ep ON ep.consumible_id = c.id
        WHERE c.id IN ({_en(ids)}) AND c.obras_id = %s AND c.nodo_id = %s
        FOR UPDATE
    """, [*ids, origen, nodo_id])
    filas = {fila["id"]: fila for fila in cursor.fetchall()}

    if len(filas) != len(ids):
        raise ValueError("Algún consumible no está en la obra de origen de tu nodo.")

    for id_consumible, cantidad in pedidos:
        fila = filas[id_consumible]
        if fila["cantidad"] < cantidad:
            descripcion = " ".join(
                str(parte) for parte in (fila["nombre"], fila["modelo"], fila["talle"] and f"talle {fila['talle']}") if parte
            )
            raise ValueError(
                f"No hay stock suficiente de {descripcion} en el origen "
                f"(hay {fila['cantidad']}, se pidieron {cantidad})."
            )
    return filas


def _sumar_en_destino(cursor, fila, cantidad, destino):
    """
    Suma la cantidad a la fila del mismo consumible en la obra destino
    (mismo tipo, marca, nombre, modelo, unidad y talle). Si no existe, la crea
    copiando los datos del origen (y su talle si es un elemento de proteccion).
    """
    existente = consumibles_service.buscar_igual(cursor, fila["nodo_id"], destino, fila, excluir_id=fila["id"])

    if existente is not None:
        consumibles_service.sumar_cantidad(cursor, existente, cantidad)
        return

    cursor.execute("""
        INSERT INTO consumibles (tipos_consumibles_id, marca_id, nombre, modelo, cantidad,
                                 unidad_medida, obras_id, nodo_id, comentarios, codigo, precio)
        SELECT tipos_consumibles_id, marca_id, nombre, modelo, %s,
               unidad_medida, %s, nodo_id, comentarios, codigo, precio
        FROM consumibles WHERE id = %s
    """, (cantidad, destino, fila["id"]))
    nuevo_id = cursor.lastrowid

    if fila["es_proteccion"]:
        cursor.execute(
            "INSERT INTO elementos_proteccion (consumible_id, talle) VALUES (%s, %s)",
            (nuevo_id, fila["talle"])
        )


# Estados que puede tomar una herramienta al darla de baja
ESTADOS_BAJA = ("Perdida", "Robada", "Rota")


def obtener_estado_id(cursor, nombre):
    """Id del estado de herramienta con ese nombre, o None si no existe."""
    cursor.execute("SELECT id FROM estados WHERE estado = %s", (nombre,))
    fila = cursor.fetchone()
    return fila["id"] if fila else None


def _insertar_movimiento(cursor, origen, destino, usuario_id, nodo_id, motivo, comentario,
                         herramientas=(), consumibles=(), estado_baja_id=None):
    """Inserta el movimiento y lo que viajo en el. No toca el inventario."""
    cursor.execute("""
        INSERT INTO movimientos (fecha, ubicacion_origen, ubicacion_destino, colaborador,
                                 nodo_id, motivo, comentario, estado_baja_id)
        VALUES (CURRENT_DATE(), %s, %s, %s, %s, %s, %s, %s)
    """, (origen, destino, usuario_id, nodo_id, motivo, comentario or "", estado_baja_id))
    movimiento_id = cursor.lastrowid

    for id_herramienta in herramientas:
        cursor.execute(
            "INSERT INTO movimientos_herramientas (movimiento_id, herramienta_id) VALUES (%s, %s)",
            (movimiento_id, id_herramienta)
        )
    for id_consumible, cantidad in consumibles:
        cursor.execute(
            "INSERT INTO movimientos_consumibles (movimiento_id, consumible_id, cantidad, precio_unitario) "
            "SELECT %s, id, %s, precio FROM consumibles WHERE id = %s",
            (movimiento_id, cantidad, id_consumible)
        )
    return movimiento_id


def registrar_ingreso(cursor, destino, usuario_id, nodo_id, comentario, herramientas=(), consumibles=()):
    """
    Registra el ingreso de algo que se acaba de dar de alta (una herramienta
    nueva o el stock inicial de un consumible). Solo deja el historial: el
    alta ya lo puso en la obra destino.
    """
    return _insertar_movimiento(
        cursor, None, destino, usuario_id, nodo_id, "Ingreso", comentario,
        herramientas=herramientas, consumibles=consumibles
    )


def marcar_rotas(cursor, ids):
    """Deja en estado Rota herramientas ya validadas por registrar_movimiento."""
    cursor.execute(
        f"UPDATE herramientas SET estados_id = %s WHERE id IN ({_en(ids)})",
        [obtener_estado_id(cursor, "Rota"), *ids])


def anotar_rotas(cursor, movimiento_id, ids):
    """Guarda en el historial que estas herramientas salieron rotas del origen."""
    cursor.execute(
        f"UPDATE movimientos_herramientas SET rota = TRUE "
        f"WHERE movimiento_id = %s AND herramienta_id IN ({_en(ids)})",
        [movimiento_id, *ids])


def registrar_movimiento(cursor, datos, usuario_id, nodo_id):
    """
    Registra un movimiento con sus herramientas y consumibles y actualiza
    el inventario en la misma transaccion:

    - Con destino (traslado, asignacion, devolucion...): las herramientas pasan
      a la obra destino; el stock de cada consumible se resta en el origen y se
      suma en la fila igual del destino.
    - Sin destino (baja): las herramientas quedan sin ubicacion y con el estado
      de la baja (Perdida, Robada o Rota); los consumibles solo se restan
      (se usaron, se entregaron o se perdieron).

    datos: ubicacion_origen, ubicacion_destino (None en una baja), motivo,
           comentario, estado_baja (nombre, solo en bajas con herramientas),
           herramientas [ids], consumibles [(id, cantidad)]

    Lanza ValueError si algo no es valido; la ruta hace el rollback.
    Devuelve el id del movimiento creado.
    """
    origen = datos["ubicacion_origen"]
    destino = datos["ubicacion_destino"]
    herramientas = datos["herramientas"]
    consumibles = datos["consumibles"]

    obras = [obra for obra in (origen, destino) if obra is not None]
    cursor.execute(
        f"SELECT id FROM obras WHERE id IN ({_en(obras)}) AND nodo_id = %s",
        [*obras, nodo_id]
    )
    if len(cursor.fetchall()) != len(obras):
        raise ValueError("El origen o el destino no pertenecen a tu nodo.")

    estado_baja_id = None
    if destino is None and (herramientas or datos.get("estado_baja")):
        estado_baja_id = obtener_estado_id(cursor, datos["estado_baja"])
        if estado_baja_id is None:
            raise ValueError(f"No existe el estado {datos['estado_baja']}.")

    if herramientas:
        _verificar_herramientas(cursor, herramientas, origen, nodo_id)
    filas_consumibles = _verificar_consumibles(cursor, consumibles, origen, nodo_id) if consumibles else {}

    movimiento_id = _insertar_movimiento(
        cursor, origen, destino, usuario_id, nodo_id, datos["motivo"], datos.get("comentario"),
        herramientas=herramientas, consumibles=consumibles, estado_baja_id=estado_baja_id
    )

    if herramientas and destino is not None:
        cursor.execute(
            f"UPDATE herramientas SET obras_id = %s WHERE id IN ({_en(herramientas)})",
            [destino, *herramientas]
        )
    elif herramientas:
        cursor.execute(
            f"UPDATE herramientas SET obras_id = NULL, estados_id = %s WHERE id IN ({_en(herramientas)})",
            [estado_baja_id, *herramientas]
        )

    for id_consumible, cantidad in consumibles:
        cursor.execute(
            "UPDATE consumibles SET cantidad = cantidad - %s WHERE id = %s",
            (cantidad, id_consumible)
        )
        if destino is not None:
            _sumar_en_destino(cursor, filas_consumibles[id_consumible], cantidad, destino)

    return movimiento_id
