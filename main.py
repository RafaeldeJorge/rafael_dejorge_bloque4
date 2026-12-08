from fastapi import FastAPI, HTTPException

from app import logic
from app.database import create_tables
from app.modelos import Player, PlayerCreate

create_tables()

app = FastAPI()


@app.post("/items", status_code=201)
def create_item(data: PlayerCreate) -> Player:
    return logic.create_player(data)


@app.get("/items")
def list_items() -> list[Player]:
    return logic.get_all_players()


@app.get("/items/{item_id}")
def get_item(item_id: int) -> Player:
    player = logic.get_player(item_id)
    if player is None:
        raise HTTPException(status_code=404, detail="Jugador no encontrado")
    return player