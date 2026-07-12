import mysql.connector

def conectar_deb():
    try:
        conexion= mysql.connector.connect(
            host='localhost',
            user='root',
            password='$Spinetta',
            database='inventario'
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
    
