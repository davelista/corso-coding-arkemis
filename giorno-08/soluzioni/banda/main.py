"""LA BANDA · soluzione, come corretta insieme al giorno 8.

Avvio (dalla cartella banda, con il venv acceso):
    fastapi dev main.py          poi aprite http://127.0.0.1:8000/docs
Test (in un secondo terminale):
    pytest -v

Si tocca SOLO questo file, dalla riga «TOCCA A VOI» in giù.
"""
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="La banda di Lupin")


class CompliceNuovo(BaseModel):
    """Quello che il client manda: tutto tranne l'id."""
    nome: str = Field(min_length=1)
    specialita: str = Field(min_length=1)
    quota: int = Field(ge=0, le=100)   # la sua parte del bottino, in percentuale


class Complice(CompliceNuovo):
    """Quello che il server restituisce: con l'id."""
    id: int


# Il registro: un dizionario da id a complice.
banda: dict[int, Complice] = {}


def prossimo_id() -> int:
    return max(banda, default=0) + 1


def ricarica() -> None:
    """Rimette la banda com'era (la usano i test)."""
    banda.clear()
    for id, nome, specialita, quota in [
        (1, "Grognard", "scasso", 25),
        (2, "Victoire", "informazioni", 25),
        (3, "Le Ballu", "fuga", 20),
    ]:
        banda[id] = Complice(id=id, nome=nome, specialita=specialita, quota=quota)


ricarica()


# ============================================================ GLI ESEMPI (già fatti)
@app.get("/complici")
def lista_complici(specialita: str | None = None) -> list[Complice]:
    return [c for c in banda.values() if specialita is None or c.specialita == specialita]


@app.get("/complici/{complice_id}")
def leggi_complice(complice_id: int) -> Complice:
    complice = banda.get(complice_id)
    if complice is None:
        raise HTTPException(status_code=404, detail="Complice non trovato")
    return complice


# ============================================================ SOLUZIONE (+ extra)
@app.post("/complici", status_code=status.HTTP_201_CREATED)
def nuovo_complice(dati: CompliceNuovo) -> Complice:
    for complice in banda.values():
        if complice.nome == dati.nome:
            raise HTTPException(status_code=409, detail="Nome già nella banda")
    complice = Complice(id=prossimo_id(), nome=dati.nome, specialita=dati.specialita, quota=dati.quota)
    banda[complice.id] = complice
    return complice


@app.put("/complici/{complice_id}")
def aggiorna_complice(complice_id: int, dati: CompliceNuovo) -> Complice:
    leggi_complice(complice_id)   # il 404
    complice = Complice(id=complice_id, nome=dati.nome, specialita=dati.specialita, quota=dati.quota)
    banda[complice_id] = complice
    return complice


@app.delete("/complici/{complice_id}", status_code=status.HTTP_204_NO_CONTENT)
def caccia_complice(complice_id: int) -> None:
    leggi_complice(complice_id)   # il 404
    del banda[complice_id]
