import pymysql
from database import get_connection
def conectar_rutinas_ejercicios():
    """Conecta las rutinas con sus ejercicios (plantilla)."""
    
    conexiones = [
        # Push (rutina_id = 1)
        (1, 2, 4, 10),   # Press Plano
        (1, 1, 3, 10),   # Press Inclinado
        (1, 6, 3, 10),   # Press Mancuernas
        (1, 30, 3, 12),  # Elevaciones Laterales
        (1, 28, 3, 10),  # Press Militar
        (1, 42, 3, 12),  # Press Francés
        (1, 45, 3, 12),  # Tríceps Pushdown
        
        # Pull (rutina_id = 2)
        (2, 8, 4, 10),   # Jalón al Pecho
        (2, 9, 4, 8),    # Dominadas
        (2, 10, 3, 10),  # Remo con Barra
        (2, 11, 3, 10),  # Remo con Mancuerna
        (2, 33, 3, 15),  # Facepull
        (2, 36, 3, 10),  # Curl Bíceps Barra
        (2, 38, 3, 12),  # Curl Martillo
        
        # Legs (rutina_id = 3)
        (3, 14, 4, 8),   # Sentadilla
        (3, 15, 3, 10),  # Sentadilla Hack
        (3, 20, 3, 10),  # Peso Muerto Rumano
        (3, 21, 3, 12),  # Hip Thrust
        (3, 17, 3, 12),  # Extensiones Cuádriceps
        (3, 22, 3, 12),  # Curl Femoral Sentado
        (3, 25, 4, 15),  # Gemelos de Pie
    ]
    conn = get_connection()
    if conn:
        cursor = conn.cursor()

        for rutina_id, ejercicio_id, series, reps in conexiones:
            sql = "INSERT INTO rutina_ejercicios (rutina_id, ejercicio_id, series_objetivo, reps_objetivo) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql, (rutina_id, ejercicio_id, series, reps))
        
        conn.commit()
        print(f"✅ {len(conexiones)} ejercicios conectados a sus rutinas")
        
        cursor.close()
        conn.close()
    else:
        print("❌ Error de conexión")
if __name__ == "__main__":
    conectar_rutinas_ejercicios()
