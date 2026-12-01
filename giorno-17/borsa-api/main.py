"""LA BORSA DI MARY POPPINS · l'API della demo su Docker.

Senza Docker (dalla cartella borsa-api, con il venv acceso):
    fastapi dev main.py
Con Docker (Docker Desktop acceso, dalla cartella borsa-api):
    docker build -t borsa-api .
    docker run -p 8000:8000 borsa-api
Poi aprite http://localhost:8000/docs
"""
import os

from fastapi import FastAPI, HTTPException

app = FastAPI(title="La borsa di Mary Poppins")

# Una variabile d'ambiente: se nessuno la passa, vale "Mary Poppins".
# Provate: docker run -p 8000:8000 -e TATA="Mary" borsa-api
TATA = os.getenv("TATA", "Mary Poppins")

oggetti = {
    1: {"id": 1, "nome": "Attaccapanni", "nota": "Alto quasi due metri. Nella borsa, chissà come."},
    2: {"id": 2, "nome": "Specchio", "nota": "Con la cornice dorata, per sistemare il cappello."},
    3: {"id": 3, "nome": "Lampada", "nota": "Una lampada da tavolo, già accesa."},
    4: {"id": 4, "nome": "Pianta", "nota": "In vaso, con le foglie lucide."},
    5: {"id": 5, "nome": "Metro a nastro", "nota": "Misura i bambini e dice com'è ciascuno."},
}


@app.get("/")
def benvenuto():
    return {"tata": TATA, "borsa": "/borsa"}


@app.get("/borsa")
def tutta_la_borsa():
    return list(oggetti.values())


@app.get("/borsa/{oggetto_id}")
def un_oggetto(oggetto_id: int):
    if oggetto_id not in oggetti:
        raise HTTPException(status_code=404, detail="Nella borsa questo non c'è")
    return oggetti[oggetto_id]
