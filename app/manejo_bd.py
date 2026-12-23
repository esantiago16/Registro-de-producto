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


def insertar_producto(nombre, cantidad, precio):
    conn.execute(
        "INSERT INTO herramientas (nombre, cantidad, precio) VALUES (%s, %s, %s)",
        (nombre, cantidad, precio)
    )
    conn.connection.commit()

def recuperar_productos():
    conn.execute("SELECT * FROM herramientas")
    filas = conn.fetchall()
    return filas

if __name__ == "__main__":
    crear_tabla()
    print("Tabla creada exitosamente")
    primera_herramienta = insertar_producto("Martillo", 10, 15.99)
    print("Producto insertado exitosamente")
    productos = recuperar_productos()
    print("Productos recuperados exitosamente")




