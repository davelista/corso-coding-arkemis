# Giorno 9 · SQLAlchemy e il biglietto d'oro · soluzioni da ricopiare

Giovedì 19 novembre. Il codice qui sotto è **identico** a quello delle slide e ai file in `soluzioni-repo/` (villa-orm e wonka). Si incolla nel posto del livello in `main.py`: il livello 1 della villa sostituisce le righe `# TODO` e `raise … 501`.

Per ogni livello, nel mazzo: **ieri e oggi** (o il verbo e la forma) → **passo per passo** → **dall'italiano al codice** → **il codice**. Poi `pytest -v -k livello_N` e la richiesta in Postman.

# Mattina · la villa con SQLAlchemy (`villa-orm/`)

## Livello 1 · GET /ospiti/{ospite_id} · db.get (insieme)

**In italiano:**

1. Arriva GET /ospiti/4: l'id è nel percorso
2. Chiedo alla sessione la riga con quell'id
3. Non c'è?
4. …mi fermo con un 404
5. C'è: la restituisco

```python
@app.get("/ospiti/{ospite_id}")
def leggi_ospite(ospite_id: int,
        db: Session = Depends(get_db)) -> Ospite:
    ospite = db.get(OspiteDB, ospite_id)
    if ospite is None:
        raise HTTPException(status_code=404,
                detail="Ospite non trovato")
    return ospite
```

Test: `pytest -v -k livello_1`

**In Postman:** GET {{baseUrl}}/ospiti/4 (Isabelle Moreau), poi /ospiti/99 (404). Salvatele tutte e due.

**Da dire ad alta voce:** db.get vuole la classe della tabella (OspiteDB, non Ospite) e la chiave. Restituisce None senza errori: il 404 è nostro, come stanze.get del colpo. Il parametro db è sempre uguale, in ogni rotta: db: Session = Depends(get_db). Fate vedere il SELECT nel terminale del server.

## Livello 2 · POST /ospiti · add, commit, refresh

**In italiano:**

1. Arriva POST /ospiti, con un corpo
2. Costruisco l'OspiteDB dai dati del corpo (senza id)
3. Lo metto nel carrello: db.add
4. Consegno: db.commit (INSERT, l'id lo sceglie PostgreSQL)
5. Lo rileggo: db.refresh (adesso ha l'id)
6. Lo restituisco: 201

```python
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
```

Test: `pytest -v -k livello_2`

**In Postman:** Body → raw → JSON, con Paul Sernine: 201 e id 9. Ctrl+C sul server, riaccendete, GET /ospiti: c'è ancora.

**Da dire ad alta voce:** Senza db.commit() il test «è nel database» resta rosso: è l'errore che faranno di più. Nel terminale: INSERT … RETURNING ospiti.id, poi COMMIT. L'id 9 c'è solo dopo il commit: prima è None.

## Livello 3 · DELETE /ospiti/{ospite_id} · delete, commit

**In italiano:**

1. Arriva DELETE /ospiti/8
2. Cerco l'ospite con quell'id
3. Non c'è? Mi fermo: 404
4. C'è: lo tolgo (db.delete)
5. Consegno (db.commit). Non restituisco niente: 204

```python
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
```

Test: `pytest -v -k livello_3`

**In Postman:** DELETE /ospiti/9 due volte: 204, poi 404.

**Da dire ad alta voce:** db.delete vuole l'oggetto, non l'id: per questo prima si cerca. Ieri era al contrario (si cancellava, poi si guardava RETURNING). Il 204 è nel decoratore, niente return.

## Livello 4 · PUT /guardie/{guardia_id} · modificare

**In italiano:**

1. Arriva PUT /guardie/3, con un corpo
2. Cerco la guardia: se non c'è, 404 «Guardia non trovata»
3. Cambio i quattro attributi, uno per riga, dal corpo
4. Consegno (db.commit: UPDATE) e rileggo
5. La restituisco: 200

```python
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
```

Test: `pytest -v -k livello_4`

**In Postman:** PUT /guardie/3 con stanza_id 9: Karim in cantina.

**Da dire ad alta voce:** Niente UPDATE e niente cinque %s: si cambiano gli attributi e la sessione se ne accorge (nel terminale: UPDATE guardie SET stanza_id=…). Si copiano tutti e quattro i campi anche se ne cambia uno: è una PUT, come al colpo.

## Extra della villa

**Le guardie di una stanza** è in `soluzioni-repo/villa-orm/main.py`.

**Il 409 del nome** (variante del livello 2): al posto di `db.commit()`

```python
    db.add(ospite)
    try:
        db.commit()
    except IntegrityError:          # from sqlalchemy.exc import IntegrityError
        db.rollback()
        raise HTTPException(status_code=409, detail="Nome già in lista")
```

**La stanza che non c'è** (variante del livello 4): dopo il 404 della guardia

```python
    if db.get(StanzaDB, dati.stanza_id) is None:
        raise HTTPException(status_code=404, detail="Stanza non trovata")
```

Con la soluzione così com'è, `pytest -v` dà 10 verdi e 2 rossi: i due rossi sono questi due extra.

# Pomeriggio · la fabbrica (`wonka/`)

## Livello 1 · POST /bambini · la registrazione

**In italiano:**

1. Arriva POST /bambini, con un corpo (username, nome, password)
2. Costruisco il BambinoDB: al posto della password, la sua impronta (calcola_hash)
3. Nel carrello, consegna
4. Lo rileggo e lo restituisco: 201, come Bambino (senza password)

```python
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
```

Test: `pytest -v -k livello_1`

**In Postman:** POST /bambini con Charlie (password «cioccolato»): 201, e nella risposta la password non c'è. Poi `psql -d wonka -c 'SELECT * FROM bambini'`: c'è l'impronta.

**Da dire ad alta voce:** È la POST dell'ospite con una riga diversa. Il campo si chiama password_hash perché è quello della tabella (modelli.py). Lo stampo Bambino è il filtro: nella risposta non esce niente che non sia scritto lì.

## Livello 2 · POST /login · il biglietto d'oro

**In italiano:**

1. Arriva POST /login, con username e password nel corpo (JSON, come ogni POST)
2. Cerco il bambino con quello username (db.scalar con where: non è un id)
3. Non c'è, o la password è sbagliata? 401, stesso messaggio
4. Stampo il biglietto (crea_biglietto) e lo restituisco

```python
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
```

Test: `pytest -v -k livello_2`

**In Postman:** Body → raw → JSON `{"username": "charlie", "password": "cioccolato"}`. Scripts → Post-response: `pm.collectionVariables.set("biglietto", pm.response.json().access_token);`. Send: la variabile si riempie.

**Da dire ad alta voce:** Credenziali è uno stampo come gli altri: il login è una POST normale. or: se il bambino è None, password_giusta non viene nemmeno chiamata (altrimenti None.password_hash darebbe errore). Stesso 401 per i due casi: non diciamo quali username esistono.

## Livello 3 · GET /me · la rotta protetta

**In italiano:**

1. Arriva GET /me, con il biglietto
2. Il controllore legge il biglietto e trova il bambino
3. (Biglietto falso o mancante: 401, lo fa lui)
4. Restituisco il bambino

```python
@app.get("/me")
def chi_sono(bambino: BambinoDB =
             Depends(bambino_corrente)) -> Bambino:
    return bambino
```

Test: `pytest -v -k livello_3`

**In Postman:** Authorization → Bearer Token → `{{biglietto}}`: 200. Togliete il biglietto (No Auth): 401. Su /docs: copiate access_token, lucchetto Authorize, incollatelo.

**Da dire ad alta voce:** Non c'è niente da controllare a mano: tutto il lavoro è in bambino_corrente. Il parametro è un BambinoDB, la risposta un Bambino (senza impronta). Il test del biglietto scaduto (extra) diventa verde da solo.

## Livello 4 · GET /sale/{sala_id} · le sale

**In italiano:**

1. Arriva GET /sale/3, con il biglietto
2. Cerco la sala con quell'id
3. Non c'è? 404 «Sala non trovata»
4. C'è: la restituisco, con l'ingrediente

```python
@app.get("/sale/{sala_id}")
def entra_nella_sala(sala_id: int,
        bambino: BambinoDB = Depends(bambino_corrente),
        db: Session = Depends(get_db)) -> Sala:
    sala = db.get(SalaDB, sala_id)
    if sala is None:
        raise HTTPException(status_code=404,
                detail="Sala non trovata")
    return sala
```

Test: `pytest -v -k livello_4`

**In Postman:** GET /sale/1 … /sale/5 con il biglietto: le iniziali degli ingredienti sono D, O, L, C, E.

**Da dire ad alta voce:** Niente di nuovo: è il livello 1 di stamattina più il controllore del livello 3. Il parametro bambino non si usa: c'è perché il controllore lavori. Ordine dei controlli: prima il biglietto (401), poi la sala (404).

## Il finale · la ricetta

Le sale, in ordine: **D**ragée al lampone, **O**lio di nocciola, **L**atte del fiume di cioccolato, **C**aramello filante, **E**ssenza di bollicine. La parola è **DOLCE**.

`POST /ricetta` con `{"parola": "DOLCE"}` e il biglietto → 200: «Bravo, Charlie Bucket! La ricetta della Caramella Eterna è tua.» Maiuscole e spazi non contano. Parola sbagliata: 400. Senza biglietto: 401.

## Extra della fabbrica

**PUT /me** è in `soluzioni-repo/wonka/main.py` (serve lo stampo `CambioNome`, già lì).

**Username già preso** (variante del livello 1): come il 409 della villa, con `detail="Username già preso"`.

Con la soluzione così com'è, `pytest -v` dà 16 verdi e 1 rosso: il rosso è il 409.
