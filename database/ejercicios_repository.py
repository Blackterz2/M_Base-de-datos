from database.connection import get_connection
def obtener_todos_los_ejercicios():

    # Obtener la conexión a la base de datos
    conexion = get_connection()
    
    if not conexion:
        print("❌ No hay conexión a la base de datos")
        return []
    
    #  Especificamos las columnas ORDER BY nombre para tener un orden consistente
    cursor = conexion.cursor()
    sql = "SELECT id, nombre, grupo_muscular_id FROM ejercicios ORDER BY nombre"

    cursor.execute(sql)
    resultado = cursor.fetchall()
    cursor.close() # liberamos el cursor
    return resultado

def obtener_ejercicios_por_grupo(grupo_muscular_id):
    conexion = get_connection()
    
    if not conexion:
        return []
    
    cursor = conexion.cursor()
    
    sql = "SELECT id, nombre, grupo_muscular_id FROM ejercicios WHERE grupo_muscular_id = %s ORDER BY nombre"
    
    # El segundo argumento es una TUPLA con los valores
    cursor.execute(sql, (grupo_muscular_id,))
    
    resultados = cursor.fetchall()
    cursor.close()
    
    return resultados
def obtener_grupos_musculares():
    """
    Obtiene todos los grupos musculares.
    
    Returns:
        list: Lista de diccionarios con id y nombre del grupo
    """
    
    conexion = get_connection()
    
    if not conexion:
        return []
    
    cursor = conexion.cursor()
    sql = "SELECT id, nombre FROM grupos_musculares ORDER BY nombre"
    cursor.execute(sql)
    
    resultados = cursor.fetchall()
    cursor.close()
    
    return resultados