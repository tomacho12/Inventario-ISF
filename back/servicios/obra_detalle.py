def detalle(cursor, obra_id, es_admin):
    """Inventario actual e historial de una obra. Los costos, solo para administradores."""
    def filas(sql, *params):
        cursor.execute(sql, params or (obra_id,))
        return cursor.fetchall()

    herramientas = filas("""
        SELECT t.tipos AS tipo, h.modelo, h.serie, e.estado, h.valor FROM herramientas h
        JOIN tipos_herramientas t ON t.id = h.tipos_herramientas_id
        LEFT JOIN estados e ON e.id = h.estados_id
        WHERE h.obras_id = %s ORDER BY t.tipos""")
    consumibles = filas("""
        SELECT c.id, c.nombre, t.tipo, ep.talle, c.cantidad, c.unidad_medida, c.precio
        FROM consumibles c
        JOIN tipos_consumibles t ON t.id = c.tipos_consumibles_id
        LEFT JOIN elementos_proteccion ep ON ep.consumible_id = c.id
        WHERE c.obras_id = %s AND c.cantidad > 0 ORDER BY c.nombre""")
    # Una fila por herramienta que llego a la obra o salio de ella
    historial = filas("""
        SELECT h.valor,
            MAX(m.ubicacion_destino <=> %s) AS llego,
            MAX(m.ubicacion_origen <=> %s AND e.estado = 'Rota') AS baja_rota,
            MAX(m.ubicacion_origen <=> %s AND mh.rota) AS reparable,
            MAX(m.ubicacion_origen <=> %s AND e.estado IN ('Perdida', 'Robada')) AS perdida
        FROM movimientos m
        JOIN movimientos_herramientas mh ON mh.movimiento_id = m.id
        JOIN herramientas h ON h.id = mh.herramienta_id
        LEFT JOIN estados e ON e.id = m.estado_baja_id
        WHERE m.ubicacion_origen = %s OR m.ubicacion_destino = %s
        GROUP BY h.id, h.valor""", *[obra_id] * 6)
    movidos = filas("""
        SELECT mc.cantidad, mc.precio_unitario, m.ubicacion_destino AS destino, e.estado
        FROM movimientos m
        JOIN movimientos_consumibles mc ON mc.movimiento_id = m.id
        LEFT JOIN estados e ON e.id = m.estado_baja_id
        WHERE m.ubicacion_origen = %s OR m.ubicacion_destino = %s""", obra_id, obra_id)

    def total(lista, campo, por=None):
        return float(sum((f[campo] or 0) * ((f[por] or 0) if por else 1) for f in lista))

    enviados = [m for m in movidos if m["destino"] == obra_id]
    devueltos = [m for m in movidos if m["destino"] not in (None, obra_id)]
    grupos = {clave: ([h for h in historial if h[clave]], [m for m in movidos if condicion(m)])
              for clave, condicion in (
                  ("llego", lambda m: m["destino"] == obra_id),
                  ("baja_rota", lambda m: m["destino"] is None and m["estado"] == "Rota"),
                  ("reparable", lambda m: False),
                  ("perdida", lambda m: m["destino"] is None and m["estado"] in ("Perdida", "Robada")))}

    resumen = {
        "herramientas_total": len(grupos["llego"][0]),
        "enviados": total(enviados, "cantidad"),
        "devueltos": total(devueltos, "cantidad"),
    }
    if es_admin:
        for clave, (tools, cons) in grupos.items():
            resumen["costo_" + clave] = total(tools, "valor") + total(cons, "cantidad", "precio_unitario")
        resumen["costo_devuelto"] = total(devueltos, "cantidad", "precio_unitario")
        resumen["sin_precio"] = sum(m["precio_unitario"] is None for m in movidos)
    else:
        for fila in herramientas + consumibles:
            fila.pop("valor", None)
            fila.pop("precio", None)
    return {"resumen": resumen, "herramientas": herramientas, "consumibles": consumibles}


def poner_precio(cursor, consumible_id, nodo_id, precio):
    """Precio del articulo (todas sus filas) y de sus movimientos que no tenian."""
    cursor.execute("SELECT codigo FROM consumibles WHERE id = %s AND nodo_id = %s",
                   (consumible_id, nodo_id))
    fila = cursor.fetchone()
    if fila is None:
        return False
    cursor.execute("UPDATE consumibles SET precio = %s WHERE codigo = %s AND nodo_id = %s",
                   (precio, fila["codigo"], nodo_id))
    cursor.execute("""UPDATE movimientos_consumibles mc JOIN consumibles c ON c.id = mc.consumible_id
        SET mc.precio_unitario = %s
        WHERE c.codigo = %s AND c.nodo_id = %s AND mc.precio_unitario IS NULL""",
                   (precio, fila["codigo"], nodo_id))
    return True
