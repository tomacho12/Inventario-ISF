import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def conectar_deb():
    try:
        conexion= mysql.connector.connect(
            host= os.getenv("HOST"),
            user= os.getenv("USER_DB"),
            password=  os.getenv("PASSWORD_DB"),
            database= os.getenv("BBDD")
        )
        return conexion
    
    except mysql.connector.Error as e:
          print("Error al intentar conectarte con la base de datos: ", e)

def abrir_conexion():
    '''Se encarga de abrir la conexion con la base de datos'''
    try:
        conexion = conectar_deb()
        cursor = conexion.cursor(dictionary=True)
    except Exception as error:
        conexion = None
        cursor = None
    return conexion, cursor

def cerrar_conexion(conexion, cursor):
    '''Se encarga de cerrar las conexiones tanto la conexion como el cursor'''
    if cursor is not None:
        cursor.close()
    if conexion is not None:
        conexion.close()
    
