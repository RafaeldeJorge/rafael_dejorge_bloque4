"""
PSEUDOCÓDIGO

INICIO
    DEFINIR la clase PlayerCreate (datos que envía el usuario, sin id)
        DEFINIR los atributos (nombre, descripcion, equipo, valor_mercado)
        VALIDAR que los textos no estén vacíos y que el valor de mercado no sea negativo

    DEFINIR la clase Player que HEREDA de PlayerCreate (jugador completo)
        AÑADIR el atributo id
        DEFINIR el método de clase from_row (row)
            CREAR un jugador con los datos de la fila de la base de datos (row)
            DEVOLVER el jugador creado
FIN     
""" 

import sqlite3

from pydantic import BaseModel, Field


class PlayerCreate(BaseModel):
    """Datos de un jugador que envía el usuario al crearlo o modificarlo.

    Attributes:
        nombre (str): Nombre del jugador.
        descripcion (str): Posición, pierna dominante, edad y dorsal del jugador.
        equipo (str): Equipo de LaLiga al que pertenece el jugador.
        valor_mercado (float): Valor de mercado del jugador en millones de euros.
    """
    nombre: str = Field(min_length=1, examples=["Kylian Mbappé"])
    descripcion: str = Field(min_length=1, examples=["Delantero, diestro, 27 años, dorsal 10"])
    equipo: str = Field(min_length=1, examples=["Real Madrid"])
    valor_mercado: float = Field(ge=0, examples=[200.0])


class Player(PlayerCreate):
    """Jugador completo del catálogo, tal y como se almacena en la base de datos.
    
    Attributes:
        id (int): Identificador único del jugador asignado automáticamente por la base de datos.
    """
    id: int

    @classmethod
    def from_row(cls, row: sqlite3.Row) -> "Player":
        """Crea una instancia de jugador a partir de una fila de la base de datos.

        Args:
            row (sqlite3.Row): Fila de la base de datos.

        Returns:
            Player: Instancia de jugador.
        """
        return cls(
            id=row["id"],
            nombre=row["nombre"],
            descripcion=row["descripcion"],
            equipo=row["equipo"],
            valor_mercado=row["valor_mercado"],
        )