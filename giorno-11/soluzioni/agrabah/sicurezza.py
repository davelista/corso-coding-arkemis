"""La sicurezza di Agrabah. LA SOLUZIONE."""
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

import jwt
from dotenv import load_dotenv
from fastapi import Depends, Header, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pwdlib import PasswordHash
from sqlalchemy.orm import Session

from database import get_db
from modelli import PadroneDB

# Le due chiavi stanno nel file .env: mai nel codice, mai su GitHub.
load_dotenv(Path(__file__).parent / ".env")


# ============================================================ LIVELLO 2 · LA CHIAVE DELLA CAVERNA
CHIAVE_CAVERNA = os.environ.get("CHIAVE_CAVERNA")
if not CHIAVE_CAVERNA:
    raise RuntimeError("Manca CHIAVE_CAVERNA: create il file .env (README, «Una volta sola»)")


def controlla_chiave(chiave: str | None = Header(default=None, alias="X-API-Key")) -> str:
    """Il controllore della Caverna: legge l'header X-API-Key."""
    if chiave is None:
        raise HTTPException(status_code=401, detail="Manca la chiave")
    if chiave != CHIAVE_CAVERNA:
        raise HTTPException(status_code=401, detail="Chiave sbagliata")
    return "custode"


# ============================================================ LIVELLO 3 · LE PASSWORD
password_hash = PasswordHash.recommended()


def calcola_hash(password: str) -> str:
    """Dalla password, l'impronta. Ogni volta diversa: c'è il sale."""
    return password_hash.hash(password)


def password_giusta(password: str, impronta: str) -> bool:
    """Rifà il calcolo con il sale scritto nell'impronta, e confronta."""
    return password_hash.verify(password, impronta)


# ============================================================ LIVELLO 4 · IL TOKEN
SECRET_KEY = os.environ.get("SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("Manca SECRET_KEY: create il file .env (README, «Una volta sola»)")

ALGORITMO = "HS256"
DURATA = timedelta(minutes=30)


def crea_token(padrone_id: int) -> str:
    """Un JWT con dentro chi è (sub) e quando scade (exp), firmato con la chiave segreta."""
    scadenza = datetime.now(timezone.utc) + DURATA
    dati = {"sub": str(padrone_id), "exp": scadenza}
    return jwt.encode(dati, SECRET_KEY, algorithm=ALGORITMO)


# Legge l'header «Authorization: Bearer <token>». Su /docs compare il lucchetto Authorize.
controllore = HTTPBearer(auto_error=False)


def padrone_corrente(header: HTTPAuthorizationCredentials | None = Depends(controllore),
                     db: Session = Depends(get_db)) -> PadroneDB:
    """Dal token al padrone. Niente token, token falso o scaduto, padrone sparito: 401."""
    if header is None:
        raise HTTPException(status_code=401, detail="Manca il token")
    try:
        dati = jwt.decode(header.credentials, SECRET_KEY, algorithms=[ALGORITMO])   # firma e scadenza
        padrone = db.get(PadroneDB, int(dati["sub"]))
    except jwt.InvalidTokenError:
        padrone = None
    if padrone is None:
        raise HTTPException(status_code=401, detail="Token non valido")
    return padrone
