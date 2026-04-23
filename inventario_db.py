import sqlite3

DB_NAME = "inventario.db"

def obtener_conexion():
    return sqlite3.connect(DB_NAME)


def crear_tabla():
    con = obtener_conexion()
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        descripcion TEXT,
        cantidad INTEGER NOT NULL,
        precio REAL NOT NULL,
        categoria TEXT
    )
    """)

    con.commit()
    con.close()


if __name__ == "__main__":
    crear_tabla()
    print("Base de datos creada correctamente.")
