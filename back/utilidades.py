from flask import jsonify, request
from functools import wraps
import jwt
from datetime import datetime, timedelta, timezone
import os
from dotenv import load_dotenv
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

load_dotenv()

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
        
def hasher_config():
    '''
    Crea y configura el hasher

    Post-condicion: Devuelve el objeto creado
    '''
    ph = PasswordHasher(
        time_cost=3,
        memory_cost=65536,
        parallelism=2,
        hash_len=32
    )
    return ph

def verify_password(hash:str,password:str, ph:object) -> bool:
    '''
    Esta función se encarga de verificar que el hash de la contraseña ingresada sea igual al de la contraseña que tenemos guardada

    Pre-condiciones: 
        hash:str : Debe ser la contraseña que tenemos en la DB  
        password: str : Referencia a la contraseña que ingresó el usuario para poder acceder a   su cuenta 
        ph:obj : Siendo una instancia de  PasswordHasher por lo que debe haberse creado anteriormente.

    Post-condiciones: Esto devuelve True en caso de que sea correcto o Flase en caso contrariolñv
    '''
    try:
        ph.verify(hash, password)
        return True
    except VerifyMismatchError as e:
        print(e)
        return False

def hash_password(password:str, ph:object)->str:
    '''
    Esta funcion convierte la contraseña en un hash y devuelve otro string con el hash identificatorio

    Pre-condicion: Es necesario que los parametros ingresados sean un str correspondiente a las password y el objeto passwordhasher 
    Post-condicion: devuelve un string con el hash de la contraseña   
    '''
    return ph.hash(password)

def verificar_token(funcion):
    """
    Verifica el token de incio de sesion
    """
    @wraps(funcion)
    def decorador(*args, **kwargs):

        token = request.cookies.get("token")

        if not token:
            return jsonify({"mensaje": "No autenticado"}), 401

        try:
            datos_token = jwt.decode(
                token,
                os.getenv("SECRET_KEY"),
                algorithms=["HS256"]
            )

            return funcion(datos_token,*args, **kwargs)

        except jwt.ExpiredSignatureError:
            return jsonify({"mensaje": "Token expirado"}), 401

        except jwt.InvalidTokenError:
            return jsonify({"mensaje": "Token inválido"}), 401

    return decorador


# Roles (tabla roles del seed)
ROL_ADMIN = 2


def es_admin(datos_token):
    """True si el usuario del token es administrador."""
    return datos_token["usuario"]["rol_id"] == ROL_ADMIN


def solo_admin(funcion):
    """
    Deja pasar solo a administradores (403 para el resto).
    Va debajo de @verificar_token, que le pasa los datos del token:

        @blueprint.route(...)
        @verificar_token
        @solo_admin
        def ruta(datos_token, ...):
    """
    @wraps(funcion)
    def decorador(datos_token, *args, **kwargs):
        if not es_admin(datos_token):
            return jsonify({"error": "Solo un administrador puede hacer esto."}), 403
        return funcion(datos_token, *args, **kwargs)

    return decorador


HORAS_DE_SESION = 2


def poner_cookie_de_sesion(respuesta, usuario):
    """
    Guarda en la respuesta la cookie "token" (JWT, httponly) con los datos del
    usuario: id, rol_id, nodo_id y activo. nodo_id es el nodo en el que trabaja
    (el suyo, o el que eligio un administrador).
    """
    token = jwt.encode(
        {
            "usuario": {
                "id": usuario["id"],
                "rol_id": usuario["rol_id"],
                "nodo_id": usuario["nodo_id"],
                "activo": usuario["activo"],
            },
            "exp": datetime.now(timezone.utc) + timedelta(hours=HORAS_DE_SESION),
        },
        os.getenv("SECRET_KEY"),
        algorithm="HS256",
    )
    respuesta.set_cookie("token", token, httponly=True, secure=False, samesite="Lax")
    return respuesta
