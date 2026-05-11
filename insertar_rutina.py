from database import get_connection
def insertar_rutinas():
    rutinas = [
        {"nombre": "Push", "descripcion": "Día de empuje: Pecho, Hombros, Tríceps"},
        {"nombre": "Pull", "descripcion": "Día de tracción: Espalda, Bíceps"},
        {"nombre": "Legs", "descripcion": "Día de piernas: Cuádriceps, Femoral, Glúteos"}
    ]
    
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        for rutina in rutinas:
            sql = "INSERT INTO rutinas (nombre, descripcion) VALUES (%s, %s)"
            cursor.execute(sql, (rutina["nombre"], rutina["descripcion"]))
        
        conn.commit()
        print(f"✅ {len(rutinas)} rutinas insertadas")
        
        cursor.close()
        conn.close()
if __name__ == "__main__":
    insertar_rutinas()