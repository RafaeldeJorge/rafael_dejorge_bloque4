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