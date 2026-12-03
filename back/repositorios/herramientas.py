from paginacion import paginar



class HerramientaRepositorio:
    """Centraliza las consultas SQL relacionadas con las herramientas."""

    def __init__(self, cursor):
        self.cursor = cursor

    def obtener(self, filtros, nodo_id, pagina=1):
        """Obtiene las herramientas aplicando filtros y paginación."""

        consulta = """
            SELECT
                h.id,
                th.tipos,
                m.nombre AS marca,
                h.modelo,
                h.serie,
                h.fecha_compra,
                e.estado,
                o.nombre AS ubicacion,
                h.comentarios
            FROM herramientas h
            LEFT JOIN tipos_herramientas th
                ON h.tipos_herramientas_id = th.id
            LEFT JOIN estados e
                ON h.estados_id = e.id
            LEFT JOIN marca m
                ON h.marca_id = m.id
            LEFT JOIN obras o
                ON h.obras_id = o.id
            WHERE h.nodo_id = %s
        """

        parametros = [nodo_id]

        filtros_sql = {
            "estado": "h.estados_id",
            "obra": "h.obras_id",
            "tipoherramienta": "h.tipos_herramientas_id",
            "serie": "h.serie",
            "fechacompra": "h.fecha_compra",
        }

        for nombre, columna in filtros_sql.items():
            if nombre in filtros:
                consulta += f" AND {columna} = %s"
                parametros.append(filtros[nombre])

        consulta += " ORDER BY h.id"

        return paginar(self.cursor, consulta, parametros, pagina)

    def obtener_por_id(self, herramienta_id, nodo_id=None, es_admin=False):
        """Obtiene una herramienta por ID respetando los permisos por nodo."""
        consulta = """
            SELECT
                h.id,
                h.nodo_id,
                n.nombre AS nodo,
                th.tipos,
                m.nombre AS marca,
                h.modelo,
                h.serie,
                e.estado,
                h.obras_id,
                o.nombre,
                h.comentarios
            FROM herramientas h
            LEFT JOIN tipos_herramientas th
                ON h.tipos_herramientas_id = th.id
            LEFT JOIN estados e
                ON h.estados_id = e.id
            LEFT JOIN marca m
                ON h.marca_id = m.id
            LEFT JOIN obras o
                ON h.obras_id = o.id
            LEFT JOIN nodos n
                ON h.nodo_id = n.id
            WHERE h.id = %s
        """

        parametros = [herramienta_id]

        # Los usuarios estándar solo pueden consultar su propio nodo.
        if not es_admin:
            consulta += " AND h.nodo_id = %s"
            parametros.append(nodo_id)

        self.cursor.execute(consulta, parametros)
        return self.cursor.fetchone()


    def registrar(self, datos, nodo_id):
        consulta = """
            INSERT INTO herramientas (
                tipos_herramientas_id,
                marca_id,
                modelo,
                serie,
                fecha_compra,
                valor,
                estados_id,
                obras_id,
                nodo_id,
                comentarios
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        parametros = (
            datos["tipos_herramientas_id"],
            datos["marca_id"],
            datos["modelo"],
            datos["serie"],
            datos["fecha_compra"],
            datos["valor"],
            datos["estados_id"],
            datos["obras_id"],
            nodo_id,
            datos["comentarios"],
        )

        self.cursor.execute(consulta, parametros)

    def actualizar(self, datos, herramienta_id, nodo_id=None, es_admin=False):
        consulta = """
            UPDATE herramientas
            SET
                tipos_herramientas_id = %s,
                marca_id = %s,
                modelo = %s,
                serie = %s,
                fecha_compra = %s,
                valor = %s,
                estados_id = %s,
                comentarios = %s
            WHERE id = %s
        """

        parametros = (
            datos["tipos_herramientas_id"],
            datos["marca_id"],
            datos["modelo"],
            datos["serie"],
            datos["fecha_compra"],
            datos["valor"],
            datos["estados_id"],
            datos["comentarios"],
            herramienta_id,
        )

        if not es_admin:
            consulta += " AND nodo_id = %s"
            parametros += (nodo_id,)

        self.cursor.execute(consulta, parametros)

    def tiene_movimientos_ademas_del_ingreso(self, herramienta_id):
        """True si la herramienta se movio, se dio de baja, etc. (algo mas que su alta)."""
        self.cursor.execute("""
            SELECT COUNT(*) AS total
            FROM movimientos_herramientas mh
            JOIN movimientos m ON m.id = mh.movimiento_id
            WHERE mh.herramienta_id = %s AND m.motivo <> 'Ingreso'
        """, (herramienta_id,))
        return self.cursor.fetchone()["total"] > 0

    def borrar_ingreso(self, herramienta_id):
        """
        Borra la herramienta de sus movimientos de ingreso, y los ingresos que
        quedan vacios. Se usa al eliminar una herramienta cargada por error.
        """
        self.cursor.execute(
            "SELECT movimiento_id FROM movimientos_herramientas WHERE herramienta_id = %s",
            (herramienta_id,)
        )
        movimientos = [fila["movimiento_id"] for fila in self.cursor.fetchall()]
        self.cursor.execute("DELETE FROM movimientos_herramientas WHERE herramienta_id = %s", (herramienta_id,))
        for movimiento_id in movimientos:
            self.cursor.execute("""
                DELETE FROM movimientos
                WHERE id = %s
                  AND NOT EXISTS (SELECT 1 FROM movimientos_herramientas WHERE movimiento_id = %s)
                  AND NOT EXISTS (SELECT 1 FROM movimientos_consumibles WHERE movimiento_id = %s)
            """, (movimiento_id, movimiento_id, movimiento_id))

    def eliminar(self, herramienta_id, nodo_id=None, es_admin=False):
        consulta = """
            DELETE FROM herramientas
            WHERE id = %s
        """
        parametros = (herramienta_id,)

        if not es_admin:
            consulta += " AND nodo_id = %s"
            parametros += (nodo_id,)

        self.cursor.execute(consulta, parametros)

    def obtener_ultimo_serial(self, tipo_herramienta_id):
        consulta = """
            SELECT MAX(serie) AS ultimo_serial
            FROM herramientas
            WHERE tipos_herramientas_id = %s
        """

        self.cursor.execute(consulta, (tipo_herramienta_id,))
        return self.cursor.fetchone()
