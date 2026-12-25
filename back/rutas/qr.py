import csv
import io
import zipfile

import segno
from flask import Blueprint, jsonify, send_file

from conexion import conexion_base
from utilidades import verificar_token

qr_db = Blueprint("qr", __name__)

HERRAMIENTAS = """
    SELECT h.id, h.codigo, th.tipos AS nombre, m.nombre AS marca, h.modelo, h.serie,
           e.estado, h.obras_id, o.nombre AS obra
    FROM herramientas h
    JOIN tipos_herramientas th ON th.id = h.tipos_herramientas_id
    LEFT JOIN marca m ON m.id = h.marca_id
    LEFT JOIN estados e ON e.id = h.estados_id
    LEFT JOIN obras o ON o.id = h.obras_id
    WHERE h.nodo_id = %s
"""

CONSUMIBLES = """
    SELECT c.id, c.codigo, c.nombre, m.nombre AS marca, c.modelo, ep.talle,
           c.cantidad, c.unidad_medida, c.obras_id, o.nombre AS obra
    FROM consumibles c
    LEFT JOIN marca m ON m.id = c.marca_id
    LEFT JOIN elementos_proteccion ep ON ep.consumible_id = c.id
    LEFT JOIN obras o ON o.id = c.obras_id
    WHERE c.nodo_id = %s
"""


@qr_db.route("/<codigo>", methods=["GET"])
@verificar_token
def buscar_por_codigo(datos_token, codigo):
    """Lo que corresponde a un QR escaneado, dentro del nodo del usuario."""
    parametros = (datos_token["usuario"]["nodo_id"], codigo)

    with conexion_base() as (conexion, cursor):
        cursor.execute(HERRAMIENTAS + " AND h.codigo = %s", parametros)
        herramienta = cursor.fetchone()
        if herramienta:
            return jsonify({"tipo": "herramienta", "herramienta": herramienta}), 200

        cursor.execute(CONSUMIBLES + " AND c.codigo = %s AND c.cantidad > 0", parametros)
        stock = cursor.fetchall()
        if stock:
            return jsonify({"tipo": "consumible", "stock": stock}), 200

    return jsonify({"error": "El código no corresponde a nada de tu nodo."}), 404


@qr_db.route("/exportar", methods=["GET"])
@verificar_token
def exportar(datos_token):
    """ZIP con un SVG por código (para la grabadora láser) y un índice."""
    nodo_id = datos_token["usuario"]["nodo_id"]

    with conexion_base() as (conexion, cursor):
        cursor.execute(HERRAMIENTAS + " ORDER BY h.id", (nodo_id,))
        filas = cursor.fetchall()
        cursor.execute(CONSUMIBLES + " ORDER BY c.nombre, ep.talle", (nodo_id,))
        filas += cursor.fetchall()

    archivo = io.BytesIO()
    indice = io.StringIO()
    escritor = csv.writer(indice)
    escritor.writerow(["codigo", "nombre", "marca", "modelo", "serie", "talle"])

    with zipfile.ZipFile(archivo, "w", zipfile.ZIP_DEFLATED) as comprimido:
        vistos = set()
        for fila in filas:
            if fila["codigo"] in vistos:
                continue
            vistos.add(fila["codigo"])
            svg = io.BytesIO()
            # Corrección de errores alta: tolera rayones en la superficie grabada
            segno.make(fila["codigo"], error="h", micro=False).save(
                svg, kind="svg", scale=1, unit="mm", border=4)
            comprimido.writestr(f"{fila['codigo']}.svg", svg.getvalue())
            escritor.writerow([fila.get(c) for c in ("codigo", "nombre", "marca", "modelo", "serie", "talle")])
        comprimido.writestr("indice.csv", indice.getvalue().encode("utf-8-sig"))

    archivo.seek(0)
    return send_file(archivo, mimetype="application/zip", as_attachment=True,
                     download_name="codigos_qr.zip")
