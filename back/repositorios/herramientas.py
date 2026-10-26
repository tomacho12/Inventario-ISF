
class HerramientaRepositorio:
    """Centraliza las consultas SQL relacionadas con las herramientas."""

    def __init__(self, cursor):
        self.cursor = cursor
    
    def obtener(self, filtros, nodo_id, es_admin=False):
        """Obtiene herramientas con filtros, permisos por nodo y paginación."""
        registro_por_pagina = 10
        pagina = max(1, int(filtros.get("pagina", 1)))
        offset = (pagina - 1) * registro_por_pagina

        consulta_base = """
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
            WHERE 1 = 1
        """

        parametros = []

        # El usuario estándar solo puede consultar su propio nodo.
        if not es_admin:
            consulta_base += " AND h.nodo_id = %s"
            parametros.append(nodo_id)

        # El administrador puede filtrar por un nodo específico.
        elif filtros.get("nodo"):
            consulta_base += " AND h.nodo_id = %s"
            parametros.append(int(filtros["nodo"]))

        filtros_sql = {
            "estado": "h.estados_id",
            "obra": "h.obras_id",
            "tipoherramienta": "h.tipos_herramientas_id",
            "serie": "h.serie",
            "fechacompra": "h.fecha_compra",
        }

        for nombre, columna in filtros_sql.items():
            if filtros.get(nombre):
                consulta_base += f" AND {columna} = %s"
                parametros.append(filtros[nombre])

        # Obtener la cantidad total de registros.
        consulta_cantidad = "SELECT COUNT(*) AS total " + consulta_base
        self.cursor.execute(consulta_cantidad, parametros)
        total_registros = self.cursor.fetchone()["total"]

        # Obtener las herramientas de la página solicitada.
        consulta = f"""
            SELECT
                h.id,
                h.nodo_id,
                n.nombre AS nodo,
                th.tipos,
                m.nombre AS marca,
                h.modelo,
                h.serie,
                h.fecha_compra,
                e.estado,
                o.nombre AS ubicacion,
                h.comentarios
            {consulta_base}
            ORDER BY h.id
            LIMIT %s OFFSET %s
        """

        self.cursor.execute(
            consulta,
            parametros + [registro_por_pagina, offset]
        )

        return {
            "datos": self.cursor.fetchall(),
            "total_registros": total_registros,
        }

    def obtener_por_id(self, herramienta_id, nodo_id=None, es_admin=False):
        consulta = """
            SELECT
                h.id,
                th.tipos,
                m.nombre AS marca,
                h.modelo,
                h.serie,
                e.estado,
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
            WHERE h.id = %s
        """
        parametros = [herramienta_id]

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
                obras_id = %s,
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
            datos["obras_id"],
            datos["comentarios"],
            herramienta_id,
        )

        if not es_admin:
            consulta += " AND nodo_id = %s"
            parametros += (nodo_id,)

        self.cursor.execute(consulta, parametros)

    def actualizar_ubicacion(self, ubicacion_destino, herramienta_id):
        consulta = """
            UPDATE herramientas
            SET obras_id = %s
            WHERE id = %s
        """

        self.cursor.execute(consulta, (ubicacion_destino, herramienta_id))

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

    def obtener_id_marca(self, nombre_marca):
        consulta = """
            SELECT id
            FROM marca
            WHERE nombre = %s
        """

        self.cursor.execute(consulta, (nombre_marca,))
        return self.cursor.fetchone()
