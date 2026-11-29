from bd import conexion as con

conn = con().cursor()

def crear_tabla():
    conn.execute(
        """CREATE TABLE IF NOT EXISTS herramientas (
            id SERIAL PRIMARY KEY,
            nombre VARCHAR(100) NOT NULL,
            cantidad INTEGER NOT NULL,
            precio DECIMAL(10, 2) NOT NULL
        )"""
    )
    conn.connection.commit()

crear_tabla()
print("Tabla creada exitosamente")

def insertar_herramienta(nombre, cantidad, precio):
    conn.execute(
        "INSERT INTO IF NOT EXISTS herramientas (nombre, cantidad, precio) VALUES (%s, %s, %s)",
        (nombre, cantidad, precio)
    )
    conn.connection.commit()

primera_herramienta = insertar_herramienta("Martillo", 10, 15.99)
print("Herramienta insertada exitosamente")