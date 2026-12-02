# Giorno 8 · Il colpo, passo per passo · soluzioni da ricopiare

Mercoledì 18 novembre. Il codice qui sotto è **identico** a quello delle slide e a `main.py` in questa cartella (provato con i test del colpo: livelli e finale verdi; extra e bonus restano rossi, come previsto).

Per ogni livello, nel mazzo: **il verbo e la forma** → **cosa succede ai dati** → **passo per passo** (flusso in italiano + dati giro per giro) → **dall'italiano al codice** (italiano · pseudocodice · Python, riga per riga) → **il codice** da ricopiare. Poi `pytest -v -k livello_N` e la domanda su `/docs`.

Si incolla nel posto del livello in `colpo/main.py`. Il livello 1 sostituisce le righe `# TODO` e `pass`; il livello 2 sostituisce la riga del 501.

## Livello 1 · GET, la lista

**In italiano:**

1. Arriva GET /stanze
2. Prendo un cesto vuoto
3. Prendo le stanze una alla volta
4. Se non è segreta…
5. …la metto nel cesto
6. Finite le stanze, restituisco il cesto

```python
@app.get("/stanze")
def lista_stanze() -> list[Stanza]:
    visibili = []
    for stanza in stanze.values():
        if not stanza.segreta:
            visibili.append(stanza)
    return visibili
```

Test: `pytest -v -k livello_1`

**La domanda:** Su /docs, GET /stanze: quante stanze sulla piantina? 8, la prima cifra.

**Da dire ad alta voce:** Dettagli da dire: stanza.segreta si legge con il punto, non con le quadre; append con le tonde; se il return finisce dentro il for, la lista ha una stanza sola.

## Livello 2 · GET, uno solo

**In italiano:**

1. Arriva GET /stanze/3: l'id è nel percorso
2. Cerco la stanza con quell'id
3. Non l'ho trovata?
4. …mi fermo con un 404
5. L'ho trovata: la restituisco

```python
@app.get("/stanze/{stanza_id}")
def leggi_stanza(stanza_id: int) -> Stanza:
    stanza = stanze.get(stanza_id)
    if stanza is None:
        raise HTTPException(status_code=404,
                            detail="Stanza non trovata")
    return stanza
```

Test: `pytest -v -k livello_2`

**La domanda:** GET /stanze/1, /2, /3…: la stanza segreta sotto terra (piano -1) è la 3. Seconda cifra: 3.

**Da dire ad alta voce:** Dettagli: is None, non == None (funziona anche ==, ma si scrive is); HTTPException è già importata in cima al file; detail con la S maiuscola: «Stanza non trovata».

## Livello 3 · GET con un filtro

**In italiano:**

1. Arriva GET /telecamere, forse con un filtro
2. Nessun filtro?
3. …restituisco tutte le telecamere
4. Prendo un cesto vuoto
5. Prendo le telecamere una alla volta
6. Se è nella stanza del filtro…
7. …la metto nel cesto
8. Restituisco il cesto

```python
@app.get("/telecamere")
def lista_telecamere(
        stanza_id: int | None = None) -> list[Telecamera]:
    if stanza_id is None:
        return list(telecamere.values())
    risultato = []
    for telecamera in telecamere.values():
        if telecamera.stanza_id == stanza_id:
            risultato.append(telecamera)
    return risultato
```

Test: `pytest -v -k livello_3`

**La domanda:** GET /telecamere?stanza_id=3: 5 telecamere. Terza cifra: 5. Segnatevi le accese: 4, 9, 13.

**Da dire ad alta voce:** Dettagli: int | None si legge «un intero oppure niente»; su /docs il campo stanza_id compare sotto Parameters e si può lasciare vuoto; un = solo assegna, due == confrontano.

## Livello 4 · GET, chi c'è in una stanza

**In italiano:**

1. Arriva GET /stanze/3/guardie
2. Controllo che la stanza esista: se no, 404
3. Prendo un cesto vuoto
4. Prendo le guardie una alla volta
5. Se sta davanti a questa stanza…
6. …la metto nel cesto
7. Restituisco il cesto

```python
@app.get("/stanze/{stanza_id}/guardie")
def guardie_della_stanza(stanza_id: int) -> list[Guardia]:
    leggi_stanza(stanza_id)    # se non c'è: 404
    risultato = []
    for guardia in guardie.values():
        if guardia.stanza_id == stanza_id:
            risultato.append(guardia)
    return risultato
```

Test: `pytest -v -k livello_4`

**La domanda:** GET /stanze/3/guardie: 2 guardie, id 3 e 5. Quarta cifra: 2. La combinazione è 8352.

**Da dire ad alta voce:** Dettagli: leggi_stanza deve stare sopra nel file (c'è già, livello 2); il suo return qui non ci serve, ci serve solo il 404.

## Livello 5 · POST, crea

**In italiano:**

1. Arriva POST /ospiti, con un corpo
2. Costruisco l'ospite: un id nuovo, più i dati del corpo
3. Lo metto nel dizionario, al suo id
4. Lo restituisco: 201

```python
@app.post("/ospiti", status_code=status.HTTP_201_CREATED)
def nuovo_ospite(dati: OspiteNuovo) -> Ospite:
    ospite = Ospite(id=prossimo_id(ospiti),
                    nome=dati.nome,
                    professione=dati.professione)
    ospiti[ospite.id] = ospite
    return ospite
```

Test: `pytest -v -k livello_5`

**Il piano:** POST /ospiti con {"nome": "Paul Sernine", "professione": "collezionista"}: risponde 201, id 9.

**Da dire ad alta voce:** Dettagli: status va importato (c'è già in cima); dati.nome con il punto, dati è un oggetto; la riga lunga si può andare a capo dentro le parentesi.

## Livello 6 · PUT, sostituisce

**In italiano:**

1. Arriva PUT /guardie/3, con un corpo
2. Cerco la guardia con quell'id
3. Non l'ho trovata?
4. …mi fermo con un 404
5. Costruisco la guardia nuova: id dal percorso, il resto dal corpo
6. La metto al posto della vecchia
7. La restituisco

```python
@app.put("/guardie/{guardia_id}")
def sostituisci_guardia(guardia_id: int,
                        dati: GuardiaNuova) -> Guardia:
    vecchia = guardie.get(guardia_id)
    if vecchia is None:
        raise HTTPException(status_code=404,
                            detail="Guardia non trovata")
    guardia = Guardia(id=guardia_id,
                      nome=dati.nome,
                      stanza_id=dati.stanza_id,
                      turno=dati.turno,
                      anni_servizio=dati.anni_servizio)
    guardie[guardia_id] = guardia
    return guardia
```

Test: `pytest -v -k livello_6`

**Il piano:** PUT /guardie/3 e PUT /guardie/5: stessi dati di prima, cambia solo stanza_id, 9 (la cantina).

**Da dire ad alta voce:** Dettagli: guardia_id: int prima, dati: GuardiaNuova dopo; la riga Guardia(...) va a capo dentro la parentesi, il rientro della seconda riga è libero; chi vuole: Guardia(id=guardia_id, **dati.model_dump()) fa la stessa cosa.

## Livello 7 · DELETE, cancella

**In italiano:**

1. Arriva DELETE /telecamere/4
2. La telecamera non c'è?
3. …mi fermo con un 404
4. C'è: la tolgo, chiave e scatola
5. Non restituisco niente

```python
@app.delete("/telecamere/{telecamera_id}",
            status_code=status.HTTP_204_NO_CONTENT)
def spegni_telecamera(telecamera_id: int) -> None:
    if telecamera_id not in telecamere:
        raise HTTPException(status_code=404,
                            detail="Telecamera non trovata")
    del telecamere[telecamera_id]
```

Test: `pytest -v -k livello_7`

**Il piano:** DELETE /telecamere/4, poi /9, poi /13: le telecamere accese del caveau.

**Da dire ad alta voce:** Dettagli: not in, due parole; del vuole le quadre, non le tonde; -> None dopo il def dice che non torna niente.

## La cassaforte · le richieste da /docs, tutte di fila

Senza salvare `main.py` in mezzo (a ogni salvataggio la villa torna com'era).

| # | Richiesta | Corpo da incollare | Risponde |
|---|---|---|---|
| 1 | `POST /ospiti` | `{"nome": "Paul Sernine", "professione": "collezionista"}` | 201, id 9 |
| 2 | `PUT /guardie/3` | `{"nome": "Karim Haddad", "stanza_id": 9, "turno": "notte", "anni_servizio": 20}` | 200 |
| 3 | `PUT /guardie/5` | `{"nome": "Gabriel Roux", "stanza_id": 9, "turno": "notte", "anni_servizio": 7}` | 200 |
| 4 | `DELETE /telecamere/4`, poi `/9`, poi `/13` | — | 204 |
| 5 | `POST /cassaforte/apri` | `{"combinazione": "8352"}` | 200, la collana |

Le cifre: 8 (stanze sulla piantina) · 3 (id del caveau) · 5 (telecamere nel caveau) · 2 (guardie davanti al caveau).

## La banda · POST, da ricopiare nella correzione

```python
@app.post("/complici", status_code=status.HTTP_201_CREATED)
def nuovo_complice(dati: CompliceNuovo) -> Complice:
    complice = Complice(id=prossimo_id(), nome=dati.nome,
                        specialita=dati.specialita, quota=dati.quota)
    banda[complice.id] = complice
    return complice
```

PUT e DELETE della banda: già nelle slide (riprese da ieri), identiche a `per-davide-giorno07/soluzioni/banda/main.py`.
