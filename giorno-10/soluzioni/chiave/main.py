"""IL MAGAZZINO DI WONKA · la chiave dei fornitori. SOLUZIONE."""
import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, Header, HTTPException

# ============================================================ LA CHIAVE GIUSTA (già fatto)
load_dotenv(Path(__file__).parent / ".env")
CHIAVE_MAGAZZINO = os.environ.get("CHIAVE_MAGAZZINO")
if not CHIAVE_MAGAZZINO:
    raise RuntimeError("Manca CHIAVE_MAGAZZINO: create il file .env (README, «Una volta sola»)")

FORNITORE = "Cacao del Loompaland"      # a chi abbiamo dato la chiave

app = FastAPI(title="Il magazzino di Wonka")

MAGAZZINO = {"cacao": 120, "zucchero": 300, "nocciole": 45}


@app.get("/")
def ingresso() -> dict:
    return {"messaggio": "Il magazzino di Wonka. Per entrare serve la chiave."}


# ============================================================ IL CONTROLLORE
def controlla_chiave(chiave: str | None =
        Header(default=None, alias="X-API-Key")) -> str:
    if chiave is None:
        raise HTTPException(status_code=401,
                detail="Manca la chiave")
    if chiave != CHIAVE_MAGAZZINO:
        raise HTTPException(status_code=401,
                detail="Chiave sbagliata")
    return FORNITORE


@app.get("/magazzino")
def leggi_magazzino(fornitore: str =
        Depends(controlla_chiave)) -> dict:
    return {"fornitore": fornitore, "magazzino": MAGAZZINO}
