from flask import Blueprint ,request, jsonify
from conexion import abrir_conexion, cerrar_conexion
from servicios import usuarios as servcios_usuarios
from utilidades import verificar_json, hash_password, hasher_config, verify_password
import mysql.connector

auth_db = Blueprint("auth", __name__)
listado_columnas = ["nombre" , "apellido","telefono","email","password_hash", "rol_id"]


@auth_db.route("/login", methods=["GET"])
def ingresar():
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        datos = request.get_json(silent=True)
 
        # Verificar que este el email regstrado
        usuario = servcios_usuarios.obtener_por_email(cursor, datos["email"])
        if usuario is None:
            return jsonify({"message":"Email o Contraseña incorrectos."}), 400
        
        # Verico que la contraseña sea correcta
        ph = hasher_config()
        contrasenia_hasheada =  verify_password(usuario["password_hash"], datos["password"], ph)
        if contrasenia_hasheada is False:
            return jsonify({"mensaje":"Email o Contraseña incorrectos."}), 400
        
        
        return jsonify({"mensaje":"Inicio de sesión exitoso",
                       "usuario": {
                           "id": usuario["id"], 
                           "nombre": usuario["nombre"], 
                           "apellido": usuario["apellido"],
                           "email": usuario["email"],
                           "rol": usuario["rol_id"]
                        }}), 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({'Error': 'Server error'}), 500
    
    finally:
        cerrar_conexion(conexion, cursor)