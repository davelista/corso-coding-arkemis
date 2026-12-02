"""LA LAMPADA DI AGRABAH · le quattro porte della città. LA SOLUZIONE.

Avvio (dalla cartella agrabah, con il venv acceso):
    fastapi dev main.py          poi aprite http://127.0.0.1:8000/docs
Test (in un secondo terminale):
    pytest -v
"""
from fastapi import Depends, FastAPI, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from modelli import DesiderioDB, PadroneDB, TesoroDB
from sicurezza import calcola_hash, controlla_chiave, crea_token, padrone_corrente, password_giusta

app = FastAPI(title="La lampada di Agrabah")


# ============================================================ GLI STAMPI
class TesoroNuovo(BaseModel):           # il corpo di POST e PUT
    nome: str = Field(min_length=1)
    valore: int = Field(ge=0)
    maledetto: bool = False


class Tesoro(TesoroNuovo):              # la risposta: lo stesso, con l'id
    model_config = ConfigDict(from_attributes=True)
    id: int


class PadroneNuovo(BaseModel):          # il corpo della registrazione: la password arriva in chiaro, una volta sola
    username: str = Field(min_length=3, max_length=30)
    nome: str = Field(min_length=1)
    password: str = Field(min_length=8)


class Padrone(BaseModel):               # la risposta: niente password, niente impronta
    model_config = ConfigDict(from_attributes=True)
    id: int
    username: str
    nome: str


class Credenziali(BaseModel):           # il corpo del login
    username: str
    password: str


class Token(BaseModel):                 # la risposta del login
    access_token: str
    token_type: str


class DesiderioNuovo(BaseModel):
    testo: str = Field(min_length=3)


class Desiderio(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    testo: str
    esaudito: bool


# ============================================================ LIVELLO 0 · ARRIVO AD AGRABAH
@app.get("/")
def citta() -> dict:
    return {"citta": "Agrabah"}


# ============================================================ LIVELLO 1 · IL BAZAR
@app.get("/tesori")
def lista_tesori(valore_min: int | None = None,
        maledetto: bool | None = None,
        db: Session = Depends(get_db)) -> list[Tesoro]:
    domanda = select(TesoroDB).order_by(TesoroDB.id)
    if valore_min is not None:
        domanda = domanda.where(TesoroDB.valore >= valore_min)
    if maledetto is not None:
        domanda = domanda.where(TesoroDB.maledetto == maledetto)
    return db.scalars(domanda).all()


@app.get("/tesori/{tesoro_id}")
def un_tesoro(tesoro_id: int, db: Session = Depends(get_db)) -> Tesoro:
    tesoro = db.get(TesoroDB, tesoro_id)
    if tesoro is None:
        raise HTTPException(status_code=404, detail="Tesoro non trovato")
    return tesoro


# ============================================================ LIVELLO 2 · LA CAVERNA
# Le tre rotte che scrivono hanno in più il controllore della chiave: custode = Depends(controlla_chiave)

@app.post("/tesori", status_code=status.HTTP_201_CREATED)
def crea_tesoro(dati: TesoroNuovo,
        custode: str = Depends(controlla_chiave),
        db: Session = Depends(get_db)) -> Tesoro:
    tesoro = TesoroDB(nome=dati.nome, valore=dati.valore, maledetto=dati.maledetto)
    db.add(tesoro)
    db.commit()
    db.refresh(tesoro)
    return tesoro


@app.put("/tesori/{tesoro_id}")
def cambia_tesoro(tesoro_id: int, dati: TesoroNuovo,
        custode: str = Depends(controlla_chiave),
        db: Session = Depends(get_db)) -> Tesoro:
    tesoro = db.get(TesoroDB, tesoro_id)
    if tesoro is None:
        raise HTTPException(status_code=404, detail="Tesoro non trovato")
    tesoro.nome = dati.nome
    tesoro.valore = dati.valore
    tesoro.maledetto = dati.maledetto
    db.commit()
    db.refresh(tesoro)
    return tesoro


@app.delete("/tesori/{tesoro_id}", status_code=status.HTTP_204_NO_CONTENT)
def togli_tesoro(tesoro_id: int,
        custode: str = Depends(controlla_chiave),
        db: Session = Depends(get_db)) -> None:
    tesoro = db.get(TesoroDB, tesoro_id)
    if tesoro is None:
        raise HTTPException(status_code=404, detail="Tesoro non trovato")
    db.delete(tesoro)
    db.commit()


# ============================================================ LIVELLO 3 · CHI SEI?
@app.post("/padroni", status_code=status.HTTP_201_CREATED)
def registra(dati: PadroneNuovo,
        db: Session = Depends(get_db)) -> Padrone:
    padrone = PadroneDB(username=dati.username,
                        nome=dati.nome,
                        password_hash=calcola_hash(dati.password))
    db.add(padrone)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Username già preso")
    db.refresh(padrone)
    return padrone


# ============================================================ LIVELLO 4 · LA LAMPADA
@app.post("/login")
def login(dati: Credenziali,
        db: Session = Depends(get_db)) -> Token:
    padrone = db.scalar(select(PadroneDB).where(
        PadroneDB.username == dati.username))
    if padrone is None or not password_giusta(
            dati.password, padrone.password_hash):
        raise HTTPException(status_code=401,
                detail="Username o password sbagliati")
    return Token(access_token=crea_token(padrone.id),
                 token_type="bearer")


@app.get("/me")
def chi_sono(padrone: PadroneDB =
             Depends(padrone_corrente)) -> Padrone:
    return padrone


# ============================================================ LIVELLO 5 · TRE DESIDERI
@app.post("/desideri", status_code=status.HTTP_201_CREATED)
def esprimi(dati: DesiderioNuovo,
        padrone: PadroneDB = Depends(padrone_corrente),
        db: Session = Depends(get_db)) -> Desiderio:
    if "desideri" in dati.testo.lower():                       # livello 6: la regola del Genio
        raise HTTPException(status_code=400,
                detail="Il Genio non può: niente desideri in più")
    miei = db.scalars(select(DesiderioDB).where(
        DesiderioDB.padrone_id == padrone.id)).all()
    if len(miei) >= 3:
        raise HTTPException(status_code=403,
                detail="Hai finito i desideri")
    desiderio = DesiderioDB(testo=dati.testo,
                            padrone_id=padrone.id)
    db.add(desiderio)
    db.commit()
    db.refresh(desiderio)
    return desiderio


@app.get("/desideri")
def i_miei_desideri(padrone: PadroneDB = Depends(padrone_corrente),
        db: Session = Depends(get_db)) -> list[Desiderio]:
    return db.scalars(select(DesiderioDB)
                      .where(DesiderioDB.padrone_id == padrone.id)
                      .order_by(DesiderioDB.id)).all()


@app.delete("/desideri/{desiderio_id}", status_code=status.HTTP_204_NO_CONTENT)
def ritira(desiderio_id: int,
        padrone: PadroneDB = Depends(padrone_corrente),
        db: Session = Depends(get_db)) -> None:
    desiderio = db.get(DesiderioDB, desiderio_id)
    if desiderio is None or desiderio.padrone_id != padrone.id:    # quello di un altro, per me, non esiste
        raise HTTPException(status_code=404, detail="Desiderio non trovato")
    db.delete(desiderio)
    db.commit()


# ============================================================ LIVELLO 6 · LE REGOLE DEL GENIO
@app.put("/desideri/{desiderio_id}/esaudito")
def esaudisci(desiderio_id: int,
        padrone: PadroneDB = Depends(padrone_corrente),
        db: Session = Depends(get_db)) -> Desiderio:
    if padrone.ruolo != "genio":
        raise HTTPException(status_code=403, detail="Solo il Genio esaudisce")
    desiderio = db.get(DesiderioDB, desiderio_id)
    if desiderio is None:
        raise HTTPException(status_code=404, detail="Desiderio non trovato")
    desiderio.esaudito = True
    db.commit()
    db.refresh(desiderio)
    return desiderio
