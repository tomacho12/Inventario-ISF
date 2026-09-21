from flask import jsonify, request
from functools import wraps
import jwt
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