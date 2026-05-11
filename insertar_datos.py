import pymysql
from database import get_connection


def insertar_ejercicios():
    """Inserta los ejercicios en la base de datos."""
    
    # Lista de ejercicios (diccionario)
    ejercicios = [
        # Pecho (grupo 1)
        {"nombre": "Press Inclinado", "grupo_muscular_id": 1},
        {"nombre": "Press Plano", "grupo_muscular_id": 1},
        {"nombre": "Cruce de Poleas Altas", "grupo_muscular_id": 1},
        {"nombre": "Cruce de Poleas Bajas", "grupo_muscular_id": 1},
        {"nombre": "Aperturas Mancuernas", "grupo_muscular_id": 1},
        {"nombre": "Press Mancuernas", "grupo_muscular_id": 1},
        {"nombre": "Peck Deck", "grupo_muscular_id": 1},
        
        # Espalda (grupo 2)
        {"nombre": "Jalón al Pecho", "grupo_muscular_id": 2},
        {"nombre": "Dominadas", "grupo_muscular_id": 2},
        {"nombre": "Remo con Barra", "grupo_muscular_id": 2},
        {"nombre": "Remo con Mancuerna", "grupo_muscular_id": 2},
        {"nombre": "Remo en Polea Baja", "grupo_muscular_id": 2},
        {"nombre": "Jalón Unilateral", "grupo_muscular_id": 2},
        
        # Piernas (grupo 3)
        {"nombre": "Sentadilla", "grupo_muscular_id": 3},
        {"nombre": "Sentadilla Hack", "grupo_muscular_id": 3},
        {"nombre": "Prensa", "grupo_muscular_id": 3},
        {"nombre": "Extensiones Cuádriceps", "grupo_muscular_id": 3},
        {"nombre": "Zancadas", "grupo_muscular_id": 3},
        {"nombre": "Sentadilla Búlgara", "grupo_muscular_id": 3},
        {"nombre": "Peso Muerto Rumano", "grupo_muscular_id": 3},
        {"nombre": "Hip Thrust", "grupo_muscular_id": 3},
        {"nombre": "Curl Femoral Sentado", "grupo_muscular_id": 3},
        {"nombre": "Curl Femoral Acostado", "grupo_muscular_id": 3},
        {"nombre": "Buenos Días", "grupo_muscular_id": 3},
        {"nombre": "Gemelos de Pie", "grupo_muscular_id": 3},
        {"nombre": "Gemelos Sentado", "grupo_muscular_id": 3},
        {"nombre": "Prensa de Gemelos", "grupo_muscular_id": 3},
        
        # Hombros (grupo 4)
        {"nombre": "Press Militar", "grupo_muscular_id": 4},
        {"nombre": "Press Hombro Mancuernas", "grupo_muscular_id": 4},
        {"nombre": "Elevaciones Laterales", "grupo_muscular_id": 4},
        {"nombre": "Elevaciones Frontales", "grupo_muscular_id": 4},
        {"nombre": "Remo al Mentón", "grupo_muscular_id": 4},
        {"nombre": "Facepull", "grupo_muscular_id": 4},
        {"nombre": "Pájaros Sentado", "grupo_muscular_id": 4},
        {"nombre": "Reverse Peck Deck", "grupo_muscular_id": 4},
        
        # Bíceps (grupo 5)
        {"nombre": "Curl Bíceps Barra", "grupo_muscular_id": 5},
        {"nombre": "Curl Mancuernas", "grupo_muscular_id": 5},
        {"nombre": "Curl Martillo", "grupo_muscular_id": 5},
        {"nombre": "Curl Predicador", "grupo_muscular_id": 5},
        {"nombre": "Curl Inclinado", "grupo_muscular_id": 5},
        {"nombre": "Curl Polea Baja", "grupo_muscular_id": 5},
        
        # Tríceps (grupo 6)
        {"nombre": "Press Francés", "grupo_muscular_id": 6},
        {"nombre": "Extensión Tríceps Nuca", "grupo_muscular_id": 6},
        {"nombre": "Patada de Tríceps", "grupo_muscular_id": 6},
        {"nombre": "Tríceps Pushdown", "grupo_muscular_id": 6},
        {"nombre": "Fondos", "grupo_muscular_id": 6},
        {"nombre": "Copa", "grupo_muscular_id": 6},
        
        # Core (grupo 7)
        {"nombre": "Crunch", "grupo_muscular_id": 7},
        {"nombre": "Plancha", "grupo_muscular_id": 7},
        {"nombre": "Elevación de Piernas", "grupo_muscular_id": 7},
        {"nombre": "Russian Twist", "grupo_muscular_id": 7},
        {"nombre": "Mountain Climbers", "grupo_muscular_id": 7},
    ]
    
    # Conectar a la base de datos
    conn = get_connection()
    
    if conn:
        cursor = conn.cursor()
        
        # Insertar cada ejercicio
        for ejercicio in ejercicios:
            sql = "INSERT INTO ejercicios (nombre, grupo_muscular_id) VALUES (%s, %s)"
            cursor.execute(sql, (ejercicio["nombre"], ejercicio["grupo_muscular_id"]))
        
        # Confirmar los cambios
        conn.commit()
        
        print(f"✅ {len(ejercicios)} ejercicios insertados correctamente")
        
        # Cerrar conexión
        cursor.close()
        conn.close()
    else:
        print("❌ Error de conexión")
# Ejecutar la función
if __name__ == "__main__":
    insertar_ejercicios()