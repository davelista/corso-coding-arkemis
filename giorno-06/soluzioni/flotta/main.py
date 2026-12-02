"""L'API della flotta: versione completa per il docente (tutti i test verdi, extra compresi)."""
from itertools import count
from typing import Literal

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="L'API della flotta")

Bandiera = Literal["pirata", "Marina", "Compagnia delle Indie", "mercantile"]


class NaveNuova(BaseModel):
    nome: str = Field(min_length=1, max_length=50)
    capitano: str = Field(min_length=1, max_length=50)
    bandiera: Bandiera
    cannoni: int = Field(ge=0, le=200)
    porto_base: str | None = None


class Nave(NaveNuova):
    id: int


flotta: dict[int, Nave] = {}
contatore = count(1)


def trova(nave_id: int) -> Nave:
    nave = flotta.get(nave_id)
    if nave is None:
        raise HTTPException(status_code=404, detail="Nave non trovata")
    return nave


def nome_usato(nome: str, tranne: int | None = None) -> bool:
    return any(n.nome == nome and n.id != tranne for n in flotta.values())


@app.get("/navi")
def lista_navi(bandiera: Bandiera | None = None, min_cannoni: int | None = None) -> list[Nave]:
    risultato = list(flotta.values())
    if bandiera is not None:
        risultato = [n for n in risultato if n.bandiera == bandiera]
    if min_cannoni is not None:
        risultato = [n for n in risultato if n.cannoni >= min_cannoni]
    return risultato


@app.get("/navi/{nave_id}")
def leggi_nave(nave_id: int) -> Nave:
    return trova(nave_id)


@app.post("/navi", status_code=status.HTTP_201_CREATED)
def crea_nave(dati: NaveNuova) -> Nave:
    if nome_usato(dati.nome):
        raise HTTPException(status_code=409, detail="Nome già usato")
    nave = Nave(id=next(contatore), **dati.model_dump())
    flotta[nave.id] = nave
    return nave


@app.put("/navi/{nave_id}")
def aggiorna_nave(nave_id: int, dati: NaveNuova) -> Nave:
    trova(nave_id)
    if nome_usato(dati.nome, tranne=nave_id):
        raise HTTPException(status_code=409, detail="Nome già usato")
    nave = Nave(id=nave_id, **dati.model_dump())
    flotta[nave_id] = nave
    return nave


@app.delete("/navi/{nave_id}", status_code=status.HTTP_204_NO_CONTENT)
def affonda_nave(nave_id: int) -> None:
    trova(nave_id)
    del flotta[nave_id]


NAVI_DI_PARTENZA = [
    ("Perla Nera", "Jack Sparrow", "pirata", 32, "Tortuga"),
    ("Olandese Volante", "Davy Jones", "pirata", 46, None),
    ("Queen Anne's Revenge", "Barbanera", "pirata", 40, "Nassau"),
    ("Dauntless", "James Norrington", "Marina", 50, "Port Royal"),
    ("Endeavour", "Cutler Beckett", "Compagnia delle Indie", 60, "Port Royal"),
    ("Empress", "Sao Feng", "pirata", 24, "Singapore"),
    ("Silent Mary", "Armando Salazar", "Marina", 38, None),
    ("Providence", "Hector Barbossa", "Marina", 30, "Londra"),
    ("Edinburgh Trader", "Capitano Bellamy", "mercantile", 12, "Tortuga"),
]

for nome, capitano, bandiera, cannoni, porto_base in NAVI_DI_PARTENZA:
    crea_nave(NaveNuova(nome=nome, capitano=capitano, bandiera=bandiera, cannoni=cannoni, porto_base=porto_base))
