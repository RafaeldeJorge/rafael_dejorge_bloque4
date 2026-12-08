"""
PSEUDOCÓDIGO

INICIO
    DEFINIR la ruta del archivo de la base de datos (RUTA_BD) en la raíz del proyecto

    DEFINIR función get_connection
        ABRIR la conexión con la base de datos (RUTA_BD)
        CONFIGURAR las filas para leer las columnas por su nombre
        DEVOLVER la conexión

    DEFINIR función create_tables
        OBTENER una conexión (get_connection)
        INTENTAR
            CREAR la tabla jugadores SI NO EXISTE
                (id, nombre, descripcion, equipo, valor_mercado)
            GUARDAR los cambios
        FINALMENTE
            CERRAR la conexión
FIN
"""

import sqlite3
from pathlib import Path

RUTA_BD = Path(__file__).resolve().parent.parent / "catalogo.db"


def get_connection() -> sqlite3.Connection:
    """Establece una conexión a la base de datos SQLite.

    Returns:
        sqlite3.Connection: Objeto de conexión a la base de datos.
    """
    conexion = sqlite3.connect(RUTA_BD)
    conexion.row_factory = sqlite3.Row  # Permite acceder a las filas como diccionarios
    return conexion


def create_tables() -> None:
    """Crea la tabla jugadores en la base de datos si no existe.

    La conexión se cierra automáticamente, aunque se produzca un error.
    """
    conexion = get_connection()
    try:
        conexion.execute(
            """
            CREATE TABLE IF NOT EXISTS jugadores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT NOT NULL,
                equipo TEXT NOT NULL,
                valor_mercado REAL NOT NULL
            )
            """
        )
        conexion.commit()
    finally:
        conexion.close()