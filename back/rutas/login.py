from flask import Blueprint ,request, jsonify
from dotenv import load_dotenv
from conexion import abrir_conexion, cerrar_conexion
from servicios import login as servcios_login
from utilidades import hasher_config, verify_password, verificar_json
import jwt
from datetime import datetime, timedelta
import mysql.connector
import os

auth_db = Blueprint("login", __name__)
listado_columnas = ["nombre" , "apellido","telefono","email","password_hash", "rol_id"]
load_dotenv()

@auth_db.route("/", methods=["POST"])
def ingresar():
    conexion = None
    cursor = None

    try:
        conexion, cursor = abrir_conexion()

        error = verificar_json(request, ["email", "password"])
        if error:
            return jsonify(error), 400

        datos = request.get_json(silent=True)
        print(datos)
        # Verificar que este el email regstrado
        usuario = servcios_login.obtener_por_email(cursor, datos["email"])
        if usuario is None:
            return jsonify({"error":"Email o Contraseña incorrectos."}), 401

        # Verico que la contraseña sea correcta
        ph = hasher_config()
        contrasenia_hasheada =  verify_password(usuario["password_hash"], datos["password"], ph)
        if contrasenia_hasheada is False:
            return jsonify({"error":"Email o Contraseña incorrectos."}), 401


        token = jwt.encode({
            "usuario": {
                "id": usuario["id"],
                "rol_id": usuario["rol_id"],
                "nodo_id": usuario["nodo_id"],
                "activo": usuario["activo"]
            },
            "exp": datetime.utcnow() + timedelta(hours=2)
        },
        os.getenv("SECRET_KEY"),
        algorithm="HS256")

        respuesta = jsonify({
            "mensaje": "Inicio de sesión exitoso",
            "usuario": {
                "id": usuario["id"],
                "nombre": usuario["nombre"],
                "apellido": usuario["apellido"],
                "email": usuario["email"],
                "rol_id": usuario["rol_id"],
                "nodo_id": usuario["nodo_id"],
                "activo": usuario["activo"]
            }
        })
        respuesta.set_cookie(
            "token",
            token,
            httponly=True,
            secure=False,
            samesite="Lax"
        )

        return respuesta, 200

    except mysql.connector.Error as error:
        print(error)
        return jsonify({"error": "Server error"}), 500

    finally:
        cerrar_conexion(conexion, cursor)