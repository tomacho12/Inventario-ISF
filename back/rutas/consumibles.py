from flask import Blueprint, request, jsonify
from conexion import conexion_base
from utilidades import verificar_token
from paginacion import leer_pagina
from servicios import consumibles as consumibles_service
from servicios import obras as obras_servicios
from servicios import movimientos as movimientos_servicios

consumibles_db = Blueprint("consumibles", __name__)


def leer_id_opcional(nombre):
    '''
    Lee un parametro de la query que debe ser un id positivo.
    Devuelve (valor, error): valor es None si no vino el parametro.
    '''
    valor = request.args.get(nombre)
    if valor is None or valor == "":
        return None, None
    if not valor.isdigit() or int(valor) <= 0:
        return None, f"El parámetro {nombre} es inválido."
    return int(valor), None


@consumibles_db.route("/", methods=["GET"])
@verificar_token
def obtener_consumibles(datos_token):
    '''
    Lista los consumibles del nodo del usuario.

    Parametros opcionales de la query:
        pagina: numero de pagina (por defecto 1).
        tipo: id del tipo de consumible (ej. el de calzado de seguridad).
        obra: id de la obra donde estan.
        con_stock: "true" para excluir los que tienen cantidad 0.
        talle: talle exacto (solo elementos de proteccion).
        buscar: texto a buscar en el nombre, el modelo o la marca.
    '''
    pagina, error = leer_pagina(request.args)
    if error:
        return jsonify({"error": error}), 400

    tipo_id, error = leer_id_opcional("tipo")
    if error:
        return jsonify({"error": error}), 400

    obra_id, error = leer_id_opcional("obra")
    if error:
        return jsonify({"error": error}), 400

    con_stock = request.args.get("con_stock", "false").lower()
    if con_stock not in ("true", "false"):
        return jsonify({
            "error": "El parámetro con_stock debe ser true o false."
        }), 400

    talle = request.args.get("talle", "").strip() or None
    if talle is not None and len(talle) > 10:
        return jsonify({"error": "El parámetro talle es inválido."}), 400

    buscar = request.args.get("buscar", "").strip() or None

    with conexion_base() as (conexion, cursor):
        datos = consumibles_service.obtener(
            cursor,
            datos_token["usuario"]["nodo_id"],
            pagina=pagina,
            tipo_id=tipo_id,
            obra_id=obra_id,
            con_stock=con_stock == "true",
            talle=talle,
            buscar=buscar
        )
        return jsonify(datos), 200


def validar_consumible(datos):
    '''
    Valida el cuerpo del alta de un consumible.
    Devuelve un mensaje de error, o None si los datos son validos.
    '''
    if not isinstance(datos, dict):
        return "El cuerpo debe ser un JSON válido."

    def es_id(valor):
        return isinstance(valor, int) and not isinstance(valor, bool) and valor > 0

    if not es_id(datos.get("tipos_consumibles_id")):
        return "El campo tipos_consumibles_id es obligatorio y debe ser un id válido."

    nombre = datos.get("nombre")
    if not isinstance(nombre, str) or not nombre.strip() or len(nombre) > 100:
        return "El nombre es obligatorio (hasta 100 caracteres)."

    cantidad = datos.get("cantidad")
    if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad < 0:
        return "La cantidad es obligatoria y debe ser un entero mayor o igual a 0."

    for campo in ("marca_id", "obras_id"):
        if datos.get(campo) is not None and not es_id(datos[campo]):
            return f"El campo {campo} debe ser un id válido."

    precio = datos.get("precio")
    if precio is not None and (type(precio) not in (int, float) or not 0 <= precio < 10**8):
        return "El precio debe ser un número positivo."
    for campo, largo in (("modelo", 45), ("unidad_medida", 20), ("talle", 10), ("comentarios", 1000)):
        valor = datos.get(campo)
        if valor is not None and (not isinstance(valor, str) or len(valor) > largo):
            return f"El campo {campo} debe ser texto (hasta {largo} caracteres)."

    return None


@consumibles_db.route("/", methods=["POST"])
@verificar_token
def crear_consumible(datos_token):
    '''
    Crea un consumible en el nodo del usuario.

    Campos: tipos_consumibles_id, nombre y cantidad (obligatorios); marca_id,
    modelo, unidad_medida, obras_id, comentarios y talle (opcionales).
    El talle solo se acepta en tipos de proteccion personal (es_proteccion).
    '''
    datos = request.get_json(silent=True)

    error = validar_consumible(datos)
    if error:
        return jsonify({"error": error}), 400

    datos["nombre"] = datos["nombre"].strip()
    if isinstance(datos.get("talle"), str):
        datos["talle"] = datos["talle"].strip() or None

    nodo_id = datos_token["usuario"]["nodo_id"]

    with conexion_base() as (conexion, cursor):
        tipo = consumibles_service.obtener_tipo(cursor, datos["tipos_consumibles_id"])
        if tipo is None:
            return jsonify({"error": "El tipo de consumible no existe."}), 400

        if datos.get("talle") and not tipo["es_proteccion"]:
            return jsonify({"error": "Solo los elementos de protección llevan talle."}), 400

        if datos.get("obras_id") and not obras_servicios.obra_es_del_nodo(cursor, datos["obras_id"], nodo_id):
            return jsonify({"error": "La obra no existe en tu nodo."}), 400

        # Si en la obra ya hay stock del mismo consumible, se suma ahi
        # (por ejemplo, una compra de 100 discos mas) en vez de crear otra fila
        existente = None
        if datos.get("obras_id"):
            existente = consumibles_service.buscar_igual(cursor, nodo_id, datos["obras_id"], datos)

        if existente is not None:
            consumible_id = existente
            consumibles_service.sumar_cantidad(cursor, consumible_id, datos["cantidad"])
        else:
            consumible_id = consumibles_service.crear(cursor, datos, nodo_id, tipo["es_proteccion"])

        # El stock que entra queda en el historial como un ingreso a la obra
        if datos.get("obras_id") and datos["cantidad"] > 0:
            movimientos_servicios.registrar_ingreso(
                cursor, datos["obras_id"], datos_token["usuario"]["id"], nodo_id,
                "Alta de consumible", consumibles=[(consumible_id, datos["cantidad"])]
            )
        conexion.commit()

        consumible = consumibles_service.obtener_por_id(cursor, consumible_id, nodo_id)
        # "sumado": True si se agrego a un stock que ya existia en la obra
        return jsonify({**consumible, "sumado": existente is not None}), 201
