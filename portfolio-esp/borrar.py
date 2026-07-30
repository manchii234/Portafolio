import sqlite3

def reordenar_ids(cursor):
    # Crea una tabla temporal limpia
    cursor.execute("""
        CREATE TABLE feedback_temp (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL,
            comment TEXT NOT NULL
        )
    """)
    # Copia los datos para que se asignen IDs 1, 2, 3... de nuevo
    cursor.execute("INSERT INTO feedback_temp (email, comment) SELECT email, comment FROM feedback")
    cursor.execute("DROP TABLE feedback")
    cursor.execute("ALTER TABLE feedback_temp RENAME TO feedback")

# Conectar a la base de datos
conn = sqlite3.connect("feedback.db")
cursor = conn.cursor()

# 1. Mostrar registros actuales
print("\n--- COMENTARIOS ACTUALES EN LA BASE DE DATOS ---")
cursor.execute("SELECT * FROM feedback")
filas = cursor.fetchall()

if not filas:
    print("La base de datos está completamente vacía.")
else:
    for fila in filas:
        print(f"ID: {fila[0]} | Email: {fila[1]} | Comentario: {fila[2]}")

print("-" * 48)

# 2. Opciones
print("\n¿Qué deseas hacer?")
print("• Escribe el número de ID para borrar solo esa fila.")
print("• Escribe 'TODO' para vaciar toda la base de datos.")
print("• Escribe 'FIX' para reordenar los IDs desde el 1 consecutivamente.")
print("• Presiona Enter para salir.")

opcion = input("\nTu elección: ").strip()

# 3. Procesar opción
if opcion.upper() == "TODO":
    confirmacion = input("⚠️ ¿Estás seguro de BORRAR TODO? (s/n): ").strip().lower()
    if confirmacion == "s":
        cursor.execute("DELETE FROM feedback")
        cursor.execute("DELETE FROM sqlite_sequence WHERE name = 'feedback'")
        conn.commit()
        print("💥 Se han borrado TODOS los registros.")

elif opcion.upper() == "FIX":
    if filas:
        reordenar_ids(cursor)
        conn.commit()
        print("✅ ¡Listo! Se reordenaron los IDs. Ahora van del 1 en adelante sin saltos.")
    else:
        print("La base de datos está vacía, no hay nada que reordenar.")

elif opcion.isdigit():
    cursor.execute("DELETE FROM feedback WHERE id = ?", (opcion,))
    if cursor.rowcount > 0:
        conn.commit()
        print(f"✅ Registro {opcion} borrado.")
    else:
        print(f"⚠️ No se encontró el ID {opcion}.")

else:
    print("No se realizó ningún cambio.")

conn.close()