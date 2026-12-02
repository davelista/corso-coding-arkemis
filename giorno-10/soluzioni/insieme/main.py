"""IL CONTROLLORE · scritto insieme, dal vivo (versione finale, passo 6).

Si accende con:  fastapi dev main.py     poi, in Postman: GET /saluto con il biglietto
Il biglietto:    python3 biglietto.py    (la prima riga stampata)
"""
import jwt
from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from biglietto import SECRET_KEY

app = FastAPI(title="Insieme: dal biglietto al bambino")

BAMBINI = {
    1: "Charlie",
    2: "Violetta",
}

controllore = HTTPBearer(auto_error=False)


def bambino_corrente(header: HTTPAuthorizationCredentials | None =
        Depends(controllore)) -> str:
    if header is None:
        raise HTTPException(status_code=401, detail="Manca il biglietto")
    try:
        dati = jwt.decode(header.credentials, SECRET_KEY, algorithms=["HS256"])
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Biglietto non valido")
    nome = BAMBINI.get(int(dati["sub"]))
    if nome is None:
        raise HTTPException(status_code=401, detail="Biglietto non valido")
    return nome


@app.get("/saluto")
def saluto(nome: str = Depends(bambino_corrente)) -> dict:
    return {"messaggio": f"Ciao, {nome}!"}
