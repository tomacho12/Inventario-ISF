import mysql.connector

def conectar_deb():
    try:
        conexion= mysql.connector.connect(

            host='',
            user='',
            password='',
            database=''
        )
        return conexion
    
    except mysql.connector.Error as e:
          print("Error al intentar conectarte con la base de datos", e)

print(conectar_deb())

