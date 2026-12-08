"""
PSEUDOCÓDIGO

INICIO
    DEFINIR función create_player (data)
        INSERTAR un nuevo jugador en la base de datos con insert_player
        DEVOLVER un objeto Player con el id asignado y los datos del jugador recibidos
   
    DEFINIR función get_all_players
        OBTENER todas las filas de jugadores con select_all_players
        CONVERTIR cada fila en un objeto Player con from_row
        DEVOLVER la lista de jugadores

    DEFINIR función get_player (player_id)
        OBTENER la fila del jugador con select_player_by_id
        SI no existe
            DEVOLVER None
        DEVOLVER la fila convertida en un objeto Player con from_row

    DEFINIR función update_player (player_id, data)
        ACTUALIZAR el jugador con update_player
        SI no existía
            DEVOLVER None
        DEVOLVER un objeto Player con el id y los datos actualizados

    DEFINIR función delete_player (player_id)
        BORRAR el jugador con delete_player
        DEVOLVER True si se ha eliminado, False si no existía
FIN
"""

from app import database
from app.modelos import Player, PlayerCreate


def create_player(data: PlayerCreate) -> Player:
    """Crea un nuevo jugador en la base de datos.

    Args:
        data (PlayerCreate): Datos del jugador a crear.

    Returns:
        Player: Jugador creado con su ID asignado.
    """
    new_id = database.insert_player(
        data.nombre, data.descripcion, data.equipo, data.valor_mercado
    )
    return Player(id=new_id, **data.model_dump())


def get_all_players() -> list[Player]:
    """Obtiene todos los jugadores de la base de datos.

    Returns:
        list[Player]: Lista con todos los jugadores.
    """
    return [Player.from_row(row) for row in database.select_all_players()]


def get_player(player_id: int) -> Player | None:
    """Obtiene un jugador por su ID.

    Args:
        player_id (int): ID del jugador a obtener.

    Returns:
        Player | None: Jugador encontrado o None si no existe.
    """
    row = database.select_player_by_id(player_id)
    if row is None:
        return None
    return Player.from_row(row)


def update_player(player_id: int, data: PlayerCreate) -> Player | None:
    """Actualiza un jugador existente en la base de datos.

    Args:
        player_id (int): ID del jugador a actualizar.
        data (PlayerCreate): Nuevos datos del jugador.

    Returns:
        Player | None: Jugador actualizado o None si no existe.
    """
    updated = database.update_player(
        player_id, data.nombre, data.descripcion, data.equipo, data.valor_mercado
    )
    if not updated:
        return None
    return Player(id=player_id, **data.model_dump())


def delete_player(player_id: int) -> bool:
    """Elimina un jugador de la base de datos.

    Args:
        player_id (int): ID del jugador a eliminar.

    Returns:
        bool: True si se eliminó el jugador, False si no existía.
    """
    return database.delete_player(player_id)