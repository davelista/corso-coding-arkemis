"""LA VILLA CON SQLALCHEMY · versione del docente: i livelli come nelle slide, più l'extra delle guardie.

Avvio (dalla cartella villa-orm, con il venv acceso):
    fastapi dev main.py          poi aprite http://127.0.0.1:8000/docs
Test di un livello (in un secondo terminale):
    pytest -v -k livello_1

Si tocca SOLO questo file.
"""
from typing import Literal

from fastapi import Depends, FastAPI, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import get_db
from modelli import GuardiaDB, OspiteDB, StanzaDB

app = FastAPI(title="La villa, con SQLAlchemy")


# ============================================================ GLI STAMPI DI PYDANTIC
# Gli stessi di ieri, con una riga in più nello stampo della risposta:
# from_attributes=True vuol dire «puoi leggere un oggetto con il punto» (ospite.nome),
# non solo un dizionario (ospite["nome"]). Serve perché adesso restituiamo oggetti OspiteDB.

class OspiteNuovo(BaseModel):                      # il corpo che arriva: senza id
    nome: str = Field(min_length=1)
    professione: str = Field(min_length=1)


class Ospite(OspiteNuovo):                         # la risposta che parte: con l'id
    model_config = ConfigDict(from_attributes=True)
    id: int


class GuardiaNuova(BaseModel):
    nome: str = Field(min_length=1)
    stanza_id: int
    turno: Literal["sera", "notte"]
    anni_servizio: int = Field(ge=0)


class Guardia(GuardiaNuova):
    model_config = ConfigDict(from_attributes=True)
    id: int


# ============================================================ L'ESEMPIO (già fatto)
# Ieri:  conn.execute("SELECT * FROM ospiti ORDER BY id").fetchall()
# Oggi:  la stessa domanda, scritta in Python. Il SQL lo scrive SQLAlchemy:
#        guardatelo nel terminale del server.

@app.get("/ospiti")
def lista_ospiti(db: Session = Depends(get_db)) -> list[Ospite]:
    ospiti = db.scalars(select(OspiteDB).order_by(OspiteDB.id)).all()
    return ospiti


# ============================================================ LIVELLO 1 · db.get
@app.get("/ospiti/{ospite_id}")
def leggi_ospite(ospite_id: int,
        db: Session = Depends(get_db)) -> Ospite:
    ospite = db.get(OspiteDB, ospite_id)
    if ospite is None:
        raise HTTPException(status_code=404,
                detail="Ospite non trovato")
    return ospite


# ============================================================ LIVELLO 2 · add, commit
@app.post("/ospiti",
          status_code=status.HTTP_201_CREATED)
def nuovo_ospite(dati: OspiteNuovo,
        db: Session = Depends(get_db)) -> Ospite:
    ospite = OspiteDB(nome=dati.nome,
                      professione=dati.professione)
    db.add(ospite)
    db.commit()
    db.refresh(ospite)
    return ospite


# ============================================================ LIVELLO 3 · delete
@app.delete("/ospiti/{ospite_id}",
        status_code=status.HTTP_204_NO_CONTENT)
def cancella_ospite(ospite_id: int,
        db: Session = Depends(get_db)) -> None:
    ospite = db.get(OspiteDB, ospite_id)
    if ospite is None:
        raise HTTPException(status_code=404,
                detail="Ospite non trovato")
    db.delete(ospite)
    db.commit()


# ============================================================ LIVELLO 4 · modificare
@app.put("/guardie/{guardia_id}")
def sposta_guardia(guardia_id: int, dati: GuardiaNuova,
        db: Session = Depends(get_db)) -> Guardia:
    guardia = db.get(GuardiaDB, guardia_id)
    if guardia is None:
        raise HTTPException(status_code=404,
                detail="Guardia non trovata")
    guardia.nome = dati.nome
    guardia.stanza_id = dati.stanza_id
    guardia.turno = dati.turno
    guardia.anni_servizio = dati.anni_servizio
    db.commit()
    db.refresh(guardia)
    return guardia


# ============================================================ EXTRA · le guardie di una stanza
@app.get("/stanze/{stanza_id}/guardie")
def guardie_della_stanza(stanza_id: int,
        db: Session = Depends(get_db)) -> list[Guardia]:
    if db.get(StanzaDB, stanza_id) is None:
        raise HTTPException(status_code=404,
                detail="Stanza non trovata")
    domanda = select(GuardiaDB).where(
        GuardiaDB.stanza_id == stanza_id).order_by(GuardiaDB.id)
    return db.scalars(domanda).all()
