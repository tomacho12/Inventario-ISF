from flask import Blueprint, request, jsonify
from conexion import conectar_deb

herramientas_db = Blueprint("herramientas", __name__)

@herramientas_db.route("/", methods=["GET"])
def obtener_herramietnas():
    conexion = None
    cursor = None

    try:
        conexion = conectar_deb()
        cursor = conexion.cursor(dictionary=True)

        consulta = """
                    SELECT 
                        h.id,
                        th.tipos,
                        h.marca,
                        h.serie,
                        e.estado,
                        o.nombre,
                        h.comentarios

                    FROM herramientas h
                    INNER JOIN tipos_herramientas th ON h.tipos_herramientas_id = th.id
                    INNER JOIN estados e ON h.estados_id = e.id 
                    INNER JOIN obras o ON h.obras_id = o.id;
                """
        
        cursor.execute(consulta)
        datos = cursor.fetchall()
        return jsonify(datos), 200

    except Exception as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500

    finally:
        if cursor is not None:
            cursor.close()
        if conexion is not None:
            conexion.close()

@herramientas_db.route("/crear", methods=["POST"])
def crear_herramientas():
    conexion = None
    cursor = None

    try:
        conexion = conectar_deb()
        cursor = conexion.cursor()

        if not request.is_json or request.content_length == 0:
            return jsonify({"error":"Invalid or missing request body"}), 400
    
        datos = request.get_json(silent=True)

        if datos is None:
            return jsonify({"error":"Invalid JSON request body"}), 400

        listado_columnas=["tipos_herramientas_id","marca","modelo","serie", "fecha_compra", "valor", "estados_id", "obras_id", "comentarios"]
        for columna in listado_columnas:
            if columna not in datos:
                return jsonify({"error":f"Missing field: {columna}"}), 400
            
        consulta = """
                INSERT INTO herramientas 
                (tipos_herramientas_id,
                marca,
                modelo,
                serie,
                fecha_compra,
                valor,
                estados_id,
                obras_id,
                comentarios)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s);
                """
        
        cursor.execute(consulta, 
                    (
                    datos["tipos_herramientas_id"], 
                    datos["marca"], 
                    datos["modelo"], 
                    datos["serie"], 
                    datos["fecha_compra"], 
                    datos["valor"],
                    datos["estados_id"],
                    datos["obras_id"],
                    datos["comentarios"]
                    )
                )
        conexion.commit()
        
        return jsonify(datos), 200
    

    except Exception as error:
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        if cursor is not None:
            cursor.close()
        if conexion is not None:
            conexion.close()

@herramientas_db.route("/actualizar/<int:id>", methods=["PUT"])
def actualizar_herramientas(id):
    conexion = None
    cursor = None

    try:
        conexion = conectar_deb()
        cursor = conexion.cursor(dictionary=True)

        if not request.is_json or request.content_length == 0:
            return jsonify({"error":"Invalid or missing request body"}), 400
    
        datos = request.get_json(silent=True)

        if datos is None:
            return jsonify({"error":"Invalid JSON request body"}), 400
        
        listado_columnas=["tipos_herramientas_id","marca","modelo","serie", "fecha_compra", "valor", "estados_id", "obras_id", "comentarios"]
        for columna in listado_columnas:
            if columna not in datos:
                return jsonify({"error":f"Missing field: {columna}"}), 400


        consulta = """
                UPDATE herramientas
                SET
                tipos_herramientas_id = %s, 
                marca = %s, 
                modelo = %s, 
                serie = %s, 
                fecha_compra = %s, 
                valor = %s,
                estados_id = %s,
                obras_id = %s,
                comentarios = %s
                WHERE id = %s;
                """
        
        cursor.execute(consulta,(datos["tipos_herramientas_id"], datos["marca"], datos["modelo"], datos["serie"], datos["fecha_compra"], datos["valor"], datos["estados_id"], datos["obras_id"], datos["comentarios"], id ))
        conexion.commit()

        validacion_consulta = """
                        SELECT * FROM herramientas
                        WHERE id = %s;
                        """
        
        cursor.execute(validacion_consulta, (id,))
        dato = cursor.fetchone()
        return jsonify(dato), 200
    
    except Exception as error:
        print(error)
        return jsonify({"error": "Server error"}), 500
    
    finally:
        if cursor is not None:
            cursor.close()
        if conexion is not None:
            conexion.close()
    
@herramientas_db.route("/eliminar/<int:id>", methods=["DELETE"])
def eliminar_herramientas(id):
    conexion = None
    cursor = None

    try:
        conexion = conectar_deb()
        cursor = conexion.cursor()

        consulta = """
                DELETE FROM herramientas 
                WHERE id = %s;
                """
        
        cursor.execute(consulta, (id,))
        if cursor.rowcount == 0:
            return jsonify({"error": "Request not found"}), 404
    
        conexion.commit()
        return "", 200

    except Exception as error:
        print(error)
        return jsonify({"error": "Server error"}), 500      
    
    finally:
        if cursor is not None:
            cursor.close()
        if conexion is not None:
            conexion.close()