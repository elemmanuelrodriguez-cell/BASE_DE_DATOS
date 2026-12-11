"""
Comprueba la conexión a una base de datos MySQL remota usando variables de .env.
Establece una conexión mediante MySQL Connector/Python a partir de las
variables definidas en el archivo .env (DB_HOST, DB_NAME, DB_PORT, DB_USER,
DB_PASSWORD), consulta la versión del servidor y el nombre de la base de datos
activa, y cierra los recursos de forma segura al finalizar.

Requiere instalar:
    pip install mysql-connector-python python-dotenv
"""

import os
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

# Carga las variables de entorno desde el archivo .env
load_dotenv()

# Parámetros de conexión obtenidos desde .env
hostname = os.getenv("DB_HOST")
database = os.getenv("DB_NAME")
port = os.getenv("DB_PORT", "3306")
username = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")

connection = None
cursor = None

try:
    if not all([hostname, database, username, password]):
        raise ValueError(
            "Faltan variables obligatorias en el archivo .env "
            "(DB_HOST, DB_NAME, DB_USER, DB_PASSWORD)."
        )

    # Solicitar una conexión al servidor con los parámetros del .env
    connection = mysql.connector.connect(
        host=hostname,
        database=database,
        user=username,
        password=password,
        port=int(port),
    )

    # Ejecutar la consulta únicamente si la conexión está activa
    if connection.is_connected():
        db_info = connection.get_server_info()
        print("Connected to MySQL Server version ", db_info)

        cursor = connection.cursor()
        cursor.execute("SELECT DATABASE();")

        record = cursor.fetchone()
        print("Connected to database: ", record)

except ValueError as ve:
    print("Configuration error:", ve)

except Error as e:
    print("Error while connecting to MySQL", e)

finally:
    if cursor is not None:
        cursor.close()
    if connection is not None and connection.is_connected():
        connection.close()
        print("MySQL connection is closed")
