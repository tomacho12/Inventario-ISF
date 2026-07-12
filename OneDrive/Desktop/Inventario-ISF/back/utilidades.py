from flask import jsonify

def verificar_json(request, listado_columnas:list):
    """
    Verifica que el request sea correcto y valida que el json con las columnas que tiene la db

    Pre-condicion: Es necesario pasarle el request que se va a revisar y la lista
    Pos-cindicion: Devuelve el error en caso de que exista.
    """
    if not request.is_json or request.content_length == 0:
        return {"error":"Invalid or missing request body"}
    
    datos = request.get_json(silent=True)

    if datos is None:
        return {"error":"Invalid JSON request body"}

    for columna in listado_columnas:
        if columna not in datos:
            return {"error":f"Missing field: {columna}"}
        
def crear_conexiones_vacias():
    conexion = None
    cursor = None
    return conexion, cursor