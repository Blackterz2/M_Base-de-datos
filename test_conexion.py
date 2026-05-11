
from database.ejercicios_repository import obtener_todos_los_ejercicios
print("=== Probando conexion ===")
ejercicios = obtener_todos_los_ejercicios()
print(f"Se encontraron {len(ejercicios)} ejercicios")
print("\nPrimeros 7 ejercicios:")
for e in ejercicios[:7]:
    print(f"  - {e['nombre']} (grupo: {e['grupo_muscular_id']})")
