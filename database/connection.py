import pymysql
from pymysql import Error
# ============================================================
# ESTRUCTURA DE DATOS: Variable global (Singleton)
# _connection = None  --> guarda la única instancia de conexión
# ============================================================
_connection = None
def get_connection():
    """
    Retorna la única instancia de conexión a MySQL.
    Si la conexión no existe, la crea. Si ya existe, retorna la existente.
    """
    global _connection
    
    # Verificar si la conexión existe y está abierta
    if _connection is None or not _connection.open:
        try:
            # ============================================================
            # CONEXIÓN A MySQL con configuración
            # ============================================================
            _connection = pymysql.connect(
                host="localhost",   # ← CORREGIDO: era '3306'
                port=3306,          # ← CORREGIDO: faltaba el puerto
                user="root",
                password="123456",
                database="gym_bd",
                charset="utf8mb4",   # ← CORREGIDO: era 'chatset'
                cursorclass=pymysql.cursors.DictCursor  # Retorna diccionarios
            )
            
            # Verificar que la conexión sea exitosa
            if _connection.open:
                print("[OK] Conexion a MySQL establecida correctamente")
            
        except Error as e:
            print(f"❌ Error al conectar con MySQL: {e}")
            _connection = None
            return None
    
    return _connection
def close_connection():
    """
    Cierra la conexión a MySQL cuando la aplicación termina.
    """
    global _connection
    
    if _connection and _connection.open:
        _connection.close()
        print("🔌 Conexión a MySQL cerrada")
        _connection = None