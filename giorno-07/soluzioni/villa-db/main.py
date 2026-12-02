"""LA VILLA NEL DATABASE · versione completa per il docente (livelli ed extra).

Avvio (dalla cartella villa-db, con il venv acceso):
    fastapi dev main.py          poi aprite http://127.0.0.1:8000/docs
Test di un livello (in un secondo terminale):
    pytest -v -k livello_1

Si tocca SOLO questo file.
"""
from typing import Literal

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

from psycopg.errors import ForeignKeyViolation, UniqueViolation

from database import connetti

app = FastAPI(title="La villa, su PostgreSQL")


# Gli stampi: gli stessi di colpo/villa.py
class OspiteNuovo(BaseModel):
    nome: str = Field(min_length=1)
    professione: str = Field(min_length=1)


class Ospite(OspiteNuovo):
    id: int


class GuardiaNuova(BaseModel):
    nome: str = Field(min_length=1)
    stanza_id: int
    turno: Literal["sera", "notte"]
    anni_servizio: int = Field(ge=0)


class Guardia(GuardiaNuova):
    id: int


# ============================================================ L'ESEMPIO
@app.get("/ospiti")
def lista_ospiti() -> list[Ospite]:
    with connetti() as conn:
        righe = conn.execute("SELECT * FROM ospiti ORDER BY id").fetchall()
    return righe


# ============================================================ LIVELLO 1
@app.get("/ospiti/{ospite_id}")
def leggi_ospite(ospite_id: int) -> Ospite:
    with connetti() as conn:
        riga = conn.execute("SELECT * FROM ospiti WHERE id = %s", (ospite_id,)).fetchone()
    if riga is None:
        raise HTTPException(status_code=404, detail="Ospite non trovato")
    return riga


# ============================================================ LIVELLO 2 (+ extra: 409)
@app.post("/ospiti", status_code=status.HTTP_201_CREATED)
def nuovo_ospite(dati: OspiteNuovo) -> Ospite:
    try:
        with connetti() as conn:
            riga = conn.execute(
                """
                INSERT INTO ospiti (nome, professione)
                VALUES (%s, %s)
                RETURNING *
                """,
                (dati.nome, dati.professione),
            ).fetchone()
    except UniqueViolation:
        raise HTTPException(status_code=409, detail="Nome già in lista")
    return riga


# ============================================================ LIVELLO 3
@app.delete("/ospiti/{ospite_id}", status_code=status.HTTP_204_NO_CONTENT)
def cancella_ospite(ospite_id: int) -> None:
    with connetti() as conn:
        riga = conn.execute("DELETE FROM ospiti WHERE id = %s RETURNING id", (ospite_id,)).fetchone()
    if riga is None:
        raise HTTPException(status_code=404, detail="Ospite non trovato")


# ============================================================ LIVELLO 4 (+ extra: stanza che non esiste)
@app.put("/guardie/{guardia_id}")
def sposta_guardia(guardia_id: int, dati: GuardiaNuova) -> Guardia:
    try:
        with connetti() as conn:
            riga = conn.execute(
                """
                UPDATE guardie
                SET nome = %s, stanza_id = %s, turno = %s, anni_servizio = %s
                WHERE id = %s
                RETURNING *
                """,
                (dati.nome, dati.stanza_id, dati.turno, dati.anni_servizio, guardia_id),
            ).fetchone()
    except ForeignKeyViolation:
        raise HTTPException(status_code=404, detail="Stanza non trovata")
    if riga is None:
        raise HTTPException(status_code=404, detail="Guardia non trovata")
    return riga


# ============================================================ EXTRA: le guardie di una stanza
@app.get("/stanze/{stanza_id}/guardie")
def guardie_della_stanza(stanza_id: int) -> list[Guardia]:
    with connetti() as conn:
        stanza = conn.execute("SELECT id FROM stanze WHERE id = %s", (stanza_id,)).fetchone()
        if stanza is None:
            raise HTTPException(status_code=404, detail="Stanza non trovata")
        return conn.execute(
            "SELECT * FROM guardie WHERE stanza_id = %s ORDER BY id", (stanza_id,)
        ).fetchall()
