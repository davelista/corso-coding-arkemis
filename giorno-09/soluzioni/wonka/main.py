"""LA FABBRICA DI CIOCCOLATO · versione del docente: i livelli come nelle slide, più l'extra PUT /me.

Avvio (dalla cartella wonka, con il venv acceso):
    fastapi dev main.py          poi aprite http://127.0.0.1:8000/docs
Test di un livello (in un secondo terminale):
    pytest -v -k livello_1

Si tocca SOLO questo file.
"""
import hashlib

from fastapi import Depends, FastAPI, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import get_db
from modelli import BambinoDB, SalaDB
from sicurezza import bambino_corrente, calcola_hash, crea_biglietto, password_giusta

app = FastAPI(title="La fabbrica di cioccolato")


# ============================================================ GLI STAMPI
class BambinoNuovo(BaseModel):          # il corpo della registrazione: la password arriva in chiaro, una volta sola
    username: str = Field(min_length=3, max_length=30)
    nome: str = Field(min_length=1)
    password: str = Field(min_length=8)


class Bambino(BaseModel):               # la risposta: niente password, niente impronta
    model_config = ConfigDict(from_attributes=True)
    id: int
    username: str
    nome: str


class Credenziali(BaseModel):           # il corpo del login
    username: str
    password: str


class Biglietto(BaseModel):             # la risposta del login: il biglietto d'oro
    access_token: str
    token_type: str


class SalaInVetrina(BaseModel):         # quello che vedono tutti
    model_config = ConfigDict(from_attributes=True)
    id: int
    nome: str


class Sala(SalaInVetrina):              # quello che vede solo chi ha il biglietto
    descrizione: str
    ingrediente: str


class Ricetta(BaseModel):
    parola: str


class CambioNome(BaseModel):            # extra: PUT /me
    nome: str = Field(min_length=1)


# ============================================================ L'ESEMPIO (già fatto)
# GET /sale: la vetrina, per tutti. Niente biglietto, niente ingredienti.

@app.get("/sale")
def lista_sale(db: Session = Depends(get_db)) -> list[SalaInVetrina]:
    return db.scalars(select(SalaDB).order_by(SalaDB.id)).all()


# ============================================================ LIVELLO 1 · LA REGISTRAZIONE
@app.post("/bambini",
          status_code=status.HTTP_201_CREATED)
def registra(dati: BambinoNuovo,
        db: Session = Depends(get_db)) -> Bambino:
    bambino = BambinoDB(username=dati.username,
                        nome=dati.nome,
                        password_hash=calcola_hash(dati.password))
    db.add(bambino)
    db.commit()
    db.refresh(bambino)
    return bambino


# ============================================================ LIVELLO 2 · IL BIGLIETTO D'ORO
@app.post("/login")
def login(dati: Credenziali,
        db: Session = Depends(get_db)) -> Biglietto:
    bambino = db.scalar(select(BambinoDB).where(
        BambinoDB.username == dati.username))
    if bambino is None or not password_giusta(
            dati.password, bambino.password_hash):
        raise HTTPException(status_code=401,
                detail="Username o password sbagliati")
    return Biglietto(access_token=crea_biglietto(bambino.id),
                     token_type="bearer")


# ============================================================ LIVELLO 3 · CHI SONO?
@app.get("/me")
def chi_sono(bambino: BambinoDB =
             Depends(bambino_corrente)) -> Bambino:
    return bambino


# ============================================================ LIVELLO 4 · LE SALE
@app.get("/sale/{sala_id}")
def entra_nella_sala(sala_id: int,
        bambino: BambinoDB = Depends(bambino_corrente),
        db: Session = Depends(get_db)) -> Sala:
    sala = db.get(SalaDB, sala_id)
    if sala is None:
        raise HTTPException(status_code=404,
                detail="Sala non trovata")
    return sala


# ============================================================ EXTRA · cambiare il proprio nome
@app.put("/me")
def cambia_nome(dati: CambioNome,
        bambino: BambinoDB = Depends(bambino_corrente),
        db: Session = Depends(get_db)) -> Bambino:
    bambino.nome = dati.nome
    db.commit()
    db.refresh(bambino)
    return bambino


# ============================================================ IL FINALE (già fatto, non si tocca)
# Visitate le cinque sale, segnate la prima lettera di ogni ingrediente, in ordine di sala:
# è la parola segreta. Poi, con il biglietto: POST /ricetta con {"parola": "....."}
#
# La parola qui sotto non c'è: Wonka ha salvato solo la sua impronta (sha256). Come le password.
IMPRONTA_DELLA_PAROLA = "7ce76417849ffa258bc90c84b617c0b18ca45625ed8d9d3e6754e4f4bc2ad15b"


@app.post("/ricetta")
def prova_la_ricetta(ricetta: Ricetta, bambino: BambinoDB = Depends(bambino_corrente)) -> dict:
    impronta = hashlib.sha256(ricetta.parola.strip().upper().encode()).hexdigest()
    if impronta != IMPRONTA_DELLA_PAROLA:
        raise HTTPException(status_code=400, detail="La ricetta non torna: rivisitate le sale")
    return {"messaggio": f"Bravo, {bambino.nome}! La ricetta della Caramella Eterna è tua."}

