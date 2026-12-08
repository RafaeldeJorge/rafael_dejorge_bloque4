"""
PSEUDOCÓDIGO

INICIO
    CREAR la tabla de la base de datos SI NO EXISTE (create_tables)
    CREAR la aplicación FastAPI con título y descripción (app)

    DEFINIR la ruta POST /items (create_item)
        RECIBIR los datos del jugador (data)
        DEVOLVER el jugador creado con código de estado 201

    DEFINIR la ruta GET /items (list_items)
        DEVOLVER la lista de todos los jugadores

    DEFINIR la ruta GET /items/{item_id} (get_item)
        BUSCAR el jugador por su id (item_id)
        SI no existe
            DEVOLVER un error 404 con el mensaje "Jugador no encontrado"
        DEVOLVER el jugador encontrado
        
    DEFINIR la ruta PUT /items/{item_id} (update_item)
        ACTUALIZAR el jugador con el id (item_id) y los datos recibidos (data)
        SI no existe
            DEVOLVER un error 404 con el mensaje "Jugador no encontrado"
        DEVOLVER el jugador actualizado

    DEFINIR la ruta DELETE /items/{item_id} (delete_item)
        BORRAR el jugador con el id (item_id)
        SI no existe
            DEVOLVER un error 404 con el mensaje "Jugador no encontrado"
        DEVOLVER mensaje "Jugador eliminado correctamente"
FIN
"""

from fastapi import FastAPI, HTTPException

from app import logic
from app.database import create_tables
from app.modelos import Player, PlayerCreate

create_tables()

app = FastAPI(
    title="Catálogo de jugadores de LaLiga",
    description="API para gestionar un catálogo de jugadores de LaLiga con FastAPI y SQLite.",
)


@app.post("/items", status_code=201)
def create_item(data: PlayerCreate) -> Player:
    """Crea un nuevo jugador en el catálogo.

    Args:
        data (PlayerCreate): Datos del jugador a crear.
    
    Returns:
        Player: El jugador creado con su ID asignado.
    """
    return logic.create_player(data)


@app.get("/items")
def list_items() -> list[Player]:
    """Obtiene la lista de todos los jugadores del catálogo.
    
    Returns:
        list[Player]: Lista con todos los jugadores.
    """
    return logic.get_all_players()


@app.get("/items/{item_id}", responses={404: {"description": "Jugador no encontrado"}})
def get_item(item_id: int) -> Player:
    """Obtiene un jugador del catálogo por su ID.

    Args:
        item_id (int): ID del jugador a obtener.

    Returns:
        Player: El jugador encontrado.

    Raises:
        HTTPException: Si el jugador no existe, se lanza una excepción con código 404.
    """
    player = logic.get_player(item_id)
    if player is None:
        raise HTTPException(status_code=404, detail="Jugador no encontrado")
    return player


@app.put("/items/{item_id}", responses={404: {"description": "Jugador no encontrado"}})
def update_item(item_id: int, data: PlayerCreate) -> Player:
    """Actualiza un jugador existente en el catálogo.

    Args:
        item_id (int): ID del jugador a actualizar.
        data (PlayerCreate): Datos actualizados del jugador.

    Returns:
        Player: El jugador actualizado.

    Raises:
        HTTPException: Si el jugador no existe, se lanza una excepción con código 404.
    """
    player = logic.update_player(item_id, data)
    if player is None:
        raise HTTPException(status_code=404, detail="Jugador no encontrado")
    return player


@app.delete("/items/{item_id}", responses={404: {"description": "Jugador no encontrado"}})
def delete_item(item_id: int) -> dict:
    """Elimina un jugador del catálogo por su ID de forma permanente.

    Args:
        item_id (int): ID del jugador a eliminar.

    Returns:
        dict: Mensaje de confirmación de eliminación.

    Raises:
        HTTPException: Si el jugador no existe, se lanza una excepción con código 404.
    """
    deleted = logic.delete_player(item_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Jugador no encontrado")
    return {"message": "Jugador eliminado correctamente"}