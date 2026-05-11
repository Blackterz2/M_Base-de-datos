import pymysql

def get_connection():
    """
    Este archivo crea y retorna una conexion a la base de datos MySQL
    ¿Que es "Return"?
    Es como un funcion que te entrega algo al final.
    En este caso, entrega la conexion para que la pueda usar en otro lugar
    ----
    Creates and returns a connection to the MySQL database.
    What is 'return'?
    It is like a function that delivers something at the end.
    In this case, it delivers the connection so you can use it elsewhere.
    """
    try:
        connection = pymysql.connect(
            # Datos de mi base de datos
            host="localhost",
            port=3306,
            user="root",
            password="123456",
            database="gym_bd"
        )
        return connection
    
    except Exception as e:
        "" # Por si algo falla, esto se ejecutara 
        print(f"Error de conexion: {e}")
        return None
    
    #* Prueba de conexion

if __name__ == "__main__":

    print("Intentando conectar a MySQL...")
    conn = get_connection()
        
    if conn:
        print("✅ ¡Conexión exitosa!")
        conn.close()  # Cerrar la conexión cuando terminamos
    else:
        print("❌ No se pudo conectar")

