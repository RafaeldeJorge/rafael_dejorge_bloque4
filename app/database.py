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

    DEFINIR función insert_player (nombre, descripcion, equipo, valor_mercado)
        OBTENER una conexión (get_connection)
        INTENTAR
            INSERTAR un nuevo jugador en la tabla jugadores
            GUARDAR los cambios
            DEVOLVER el id del jugador asignado automáticamente
        FINALMENTE
            CERRAR la conexión

    DEFINIR función select_all_players
        OBTENER una conexión (get_connection)
        INTENTAR
            DEVOLVER todas las filas de la tabla jugadores
        FINALMENTE
            CERRAR la conexión

    DEFINIR función select_player_by_id (player_id)
        OBTENER una conexión (get_connection)
        INTENTAR
            BUSCAR el jugador por su id en la tabla jugadores
            DEVOLVER la fila encontrada o None si no existe
        FINALMENTE
            CERRAR la conexión

    DEFINIR función update_player (player_id, nombre, descripcion, equipo, valor_mercado)
        OBTENER una conexión (get_connection)
        INTENTAR
            ACTUALIZAR el jugador con el id que coincida con player_id
            GUARDAR los cambios
            DEVOLVER True si se actualizó, False si no se encontró, SINO False
        FINALMENTE
            CERRAR la conexión
               
    DEFINIR función delete_player (player_id)
        OBTENER una conexión (get_connection)
        INTENTAR
            BORRAR el jugador con el id que coincida con player_id
            GUARDAR los cambios
            DEVOLVER True si se eliminó, False si no se encontró, SINO False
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


def insert_player(nombre: str, descripcion: str, equipo: str, valor_mercado: float) -> int:
    """Inserta un nuevo jugador en la base de datos.

    Args:
        nombre (str): Nombre del jugador.
        descripcion (str): Descripción del jugador.
        equipo (str): Equipo del jugador.
        valor_mercado (float): Valor de mercado del jugador.

    Returns:
        int: ID del jugador insertado.
    """
    conexion = get_connection()
    try:
        cursor = conexion.execute(
            "INSERT INTO jugadores (nombre, descripcion, equipo, valor_mercado) VALUES (?, ?, ?, ?)",
            (nombre, descripcion, equipo, valor_mercado),
        )
        conexion.commit()
        return cursor.lastrowid
    finally:
        conexion.close()


def select_all_players() -> list[sqlite3.Row]:
    """Selecciona todos los jugadores de la base de datos.

    Returns:
        list[sqlite3.Row]: Lista de filas de jugadores.
    """
    conexion = get_connection()
    try:
        return conexion.execute("SELECT * FROM jugadores").fetchall()
    finally:
        conexion.close()


def select_player_by_id(player_id: int) -> sqlite3.Row | None:
    """Selecciona un jugador por su ID.

    Args:
        player_id (int): ID del jugador.

    Returns:
        sqlite3.Row | None: Fila del jugador o None si no se encuentra.
    """
    conexion = get_connection()
    try:
        return conexion.execute(
            "SELECT * FROM jugadores WHERE id = ?", (player_id,)
        ).fetchone()
    finally:
        conexion.close()


def update_player(player_id: int, nombre: str, descripcion: str, equipo: str, valor_mercado: float) -> bool:
    """Actualiza un jugador existente en la base de datos.

    Args:
        player_id (int): ID del jugador a actualizar.
        nombre (str): Nuevo nombre del jugador.
        descripcion (str): Nueva descripción del jugador.
        equipo (str): Nuevo equipo del jugador.
        valor_mercado (float): Nuevo valor de mercado del jugador.

    Returns:
        bool: True si se actualizó el jugador, False si no se encontró.
    """
    conexion = get_connection()
    try:
        cursor = conexion.execute(
            "UPDATE jugadores SET nombre = ?, descripcion = ?, equipo = ?, valor_mercado = ? WHERE id = ?",
            (nombre, descripcion, equipo, valor_mercado, player_id),
        )
        conexion.commit()
        return cursor.rowcount > 0
    finally:
        conexion.close()


def delete_player(player_id: int) -> bool:
    """Elimina un jugador de la base de datos por su ID.

    Args:
        player_id (int): ID del jugador a eliminar.

    Returns:
        bool: True si se eliminó el jugador, False si no se encontró.
    """
    conexion = get_connection()
    try:
        cursor = conexion.execute(
            "DELETE FROM jugadores WHERE id = ?", (player_id,)
        )
        conexion.commit()
        return cursor.rowcount > 0
    finally:
        conexion.close()