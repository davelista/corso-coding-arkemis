# Giorno 10 · Soluzioni

Venerdì 20 novembre. Il codice qui sotto è **identico** a quello delle slide e ai file in `soluzioni-repo/`. Wonka è la stessa di ieri: le soluzioni sono in `Giorno 9/per-davide-giorno09/SOLUZIONI.md` (sezione «Pomeriggio») e in `soluzioni-repo/wonka/main.py`, copiato qui.

# Mattina · il magazzino (`chiave/`), insieme dal vivo

**In italiano:**

1. Arriva una richiesta: leggo l'header X-API-Key (il valore finisce in `chiave`, oppure None)
2. Manca? 401 «Manca la chiave»
3. È diversa da quella giusta? 401 «Chiave sbagliata»
4. È giusta: restituisco il fornitore, e la rotta parte

```python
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
```

Test: `pytest -v` → 4 passed (lo scheletro: 1 passed, l'esempio).

**In Postman:** Authorization → API Key → Key `X-API-Key`, Value `{{chiave}}`, Add to Header: 200 con fornitore e magazzino. No Auth: 401 «Manca la chiave». Value `abc123`: 401 «Chiave sbagliata».

**Da dire ad alta voce:** il controllore non è una rotta (niente `@app`). La rotta lo chiede con `Depends(controlla_chiave)`, **senza parentesi**: la funzione la chiama FastAPI. `raise` → 401 e la rotta non parte; `return` → il valore finisce in `fornitore`, e per questo lo mettiamo nella risposta. `default=None`: senza, FastAPI risponderebbe 422 da solo e il nostro «Manca la chiave» non uscirebbe mai.

**Le domande probabili:**
- *«Perché `fornitore` se poi…?»* Lo usiamo nella risposta: è la prova che il return del controllore arriva alla rotta.
- *«Perché `Depends(controlla_chiave)` e non `controlla_chiave()`?»* Con le parentesi la chiamereste voi, subito, senza header. Date la funzione a FastAPI: la chiama lui, a ogni richiesta.
- *«Chi passa `chiave` al controllore?»* FastAPI: vede `Header(...)` nel suo parametro e lo legge dalla richiesta, come fa con i parametri delle rotte.
- *«E se due rotte vogliono la chiave?»* Ognuna mette lo stesso parametro con Depends: è il motivo per cui esiste (prima slide di Depends).

# Mattina · costruiamolo insieme (`insieme/`)

Il copione sono le slide (passi 1–7). I file finali sono in `soluzioni-repo/insieme/`.

- **Passo 1** · `password.py`: `impronta(password)` con `hashlib.sha256(password.encode()).hexdigest()`; due print uguali (825b3a89…94ba): il problema.
- **Passo 2** · `calcola_hash` con `secrets.token_hex(8)` e `return f"{sale}${impronta}"`; `password_giusta` con `split("$")` e il calcolo rifatto. Output: due righe diverse, poi True e False.
- **Passo 3** · a voce e con le slide: sha256 è troppo veloce, argon2 è lento apposta, pwdlib fa `hash` e `verify`. È il `sicurezza.py` di Wonka.
- **Passo 4** · `biglietto.py`: `crea_biglietto` con `datetime.now(timezone.utc) + timedelta(minutes=30)`, `{"sub": str(bambino_id), "exp": scadenza}`, `jwt.encode`. Sotto `if __name__ == "__main__":` print del biglietto e del decode. Il biglietto su jwt.io.
- **Passo 5** · falso (firmato con `"chiave-sbagliata"`) e scaduto (`adesso - 1 minuto`): `Respinto: Signature verification failed` e `Respinto: Signature has expired`.
- **Passo 6** · `main.py`: `bambino_corrente` con `HTTPBearer(auto_error=False)`, `jwt.decode` nel try, `BAMBINI.get(int(dati["sub"]))`; `/saluto` con `Depends(bambino_corrente)`.
- **Passo 7** · Postman: Bearer Token con il biglietto di `python3 biglietto.py` → «Ciao, Charlie!»; No Auth → 401 «Manca il biglietto»; una lettera cambiata → 401 «Biglietto non valido».

# Pomeriggio · Wonka, da capo, a due livelli

**Al latte (`wonka/`):** le rotte sono identiche a ieri. Codice di ogni livello: `Giorno 9/per-davide-giorno09/SOLUZIONI.md` (sezione «Pomeriggio») e `soluzioni-repo/wonka/main.py`. In breve:

| Livello | Rotta | Le righe che contano |
|---|---|---|
| 1 | POST /bambini | `password_hash=calcola_hash(dati.password)`, poi add, commit, refresh |
| 2 | POST /login | `db.scalar(select(BambinoDB).where(BambinoDB.username == dati.username))`, `password_giusta`, `crea_biglietto` |
| 3 | GET /me | `bambino: BambinoDB = Depends(bambino_corrente)` → `return bambino` |
| 4 | GET /sale/{sala_id} | `db.get(SalaDB, sala_id)`, None → 404, più il controllore |
| Finale | POST /ricetta | le iniziali degli ingredienti, in ordine di sala → **DOLCE** |

**Fondente (`wonka-fondente/`):** `sicurezza.py` completo è in `soluzioni-repo/wonka-fondente/sicurezza.py` (è il `sicurezza.py` del latte). Le rotte sono le stesse del latte.

```python
def calcola_hash(password: str) -> str:
    return password_hash.hash(password)


def password_giusta(password: str, impronta: str) -> bool:
    return password_hash.verify(password, impronta)


def crea_biglietto(bambino_id: int) -> str:
    scadenza = datetime.now(timezone.utc) + DURATA
    dati = {"sub": str(bambino_id), "exp": scadenza}
    return jwt.encode(dati, SECRET_KEY, algorithm=ALGORITMO)


def bambino_corrente(header: HTTPAuthorizationCredentials | None = Depends(controllore),
                     db: Session = Depends(get_db)) -> BambinoDB:
    if header is None:
        raise HTTPException(status_code=401, detail="Manca il biglietto")
    try:
        dati = jwt.decode(header.credentials, SECRET_KEY, algorithms=[ALGORITMO])
        bambino = db.get(BambinoDB, int(dati["sub"]))
    except jwt.InvalidTokenError:
        bambino = None
    if bambino is None:
        raise HTTPException(status_code=401, detail="Biglietto non valido")
    return bambino
```

Con le soluzioni: `wonka` → 16 passed, 1 failed (l'extra 409, che nella soluzione «da slide» non c'è); `wonka-fondente` → 21 passed, 1 failed (in più i 5 di `test_sicurezza.py`).
