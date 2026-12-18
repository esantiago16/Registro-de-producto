import os

import psycopg
from dotenv import load_dotenv

load_dotenv()

def conexion():
    conn = psycopg.connect(
        host="localhost",
        port=5432,
        dbname="herramientas",
        user="postgres",
        password=os.getenv("pg_password")
        )
    return conn

if __name__ == "__main__":
    conexion()
    print("Conexión exitosa a la base de datos")