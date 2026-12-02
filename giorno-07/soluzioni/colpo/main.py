"""IL COLPO · versione completa per il docente (livelli, extra e bonus).

Avvio (dalla cartella colpo, con il venv acceso):
    fastapi dev main.py          poi aprite http://127.0.0.1:8000/docs
Test di un livello (in un secondo terminale):
    pytest -v -k livello_1

Si tocca SOLO questo file. villa.py e cassaforte.py si leggono, ma non si cambiano.
"""
from fastapi import FastAPI, HTTPException, status

import cassaforte
from villa import (
    Guardia, GuardiaModifica, GuardiaNuova, Ospite, OspiteNuovo, Stanza, Telecamera,
    guardie, ospiti, prossimo_id, stanze, telecamere,
)

app = FastAPI(title="Il colpo · villa Dumarais")
app.include_router(cassaforte.router)   # la cassaforte: POST /cassaforte/apri


@app.get("/")
def home():
    return {"messaggio": "Il piano è pronto. La banda vi aspetta su /docs"}


# ============================================================ GLI ESEMPI (già fatti)
# Leggeteli bene: ogni livello è una piccola variazione di uno di questi.

@app.get("/ospiti")
def lista_ospiti() -> list[Ospite]:
    # ospiti è un dizionario: id -> oggetto Ospite.
    # .values() prende solo gli oggetti, list(...) li mette in una lista.
    return list(ospiti.values())


@app.get("/ospiti/{ospite_id}")
def leggi_ospite(ospite_id: int) -> Ospite:
    # {ospite_id} nel percorso diventa l'argomento ospite_id:  GET /ospiti/4  ->  ospite_id = 4
    ospite = ospiti.get(ospite_id)    # .get risponde None se l'id non c'è (le [] darebbero errore)
    if ospite is None:
        raise HTTPException(status_code=404, detail="Ospite non trovato")
    return ospite


# ============================================================ LIVELLO 1
@app.get("/stanze")
def lista_stanze() -> list[Stanza]:
    visibili = []
    for stanza in stanze.values():
        if not stanza.segreta:
            visibili.append(stanza)
    return visibili


# ============================================================ LIVELLO 2
@app.get("/stanze/{stanza_id}")
def leggi_stanza(stanza_id: int) -> Stanza:
    stanza = stanze.get(stanza_id)
    if stanza is None:
        raise HTTPException(status_code=404, detail="Stanza non trovata")
    return stanza


# ============================================================ LIVELLO 3 (+ extra: accesa)
@app.get("/telecamere")
def lista_telecamere(stanza_id: int | None = None, accesa: bool | None = None) -> list[Telecamera]:
    risultato = []
    for telecamera in telecamere.values():
        if stanza_id is not None and telecamera.stanza_id != stanza_id:
            continue
        if accesa is not None and telecamera.accesa != accesa:
            continue
        risultato.append(telecamera)
    return risultato


# ============================================================ LIVELLO 4
@app.get("/stanze/{stanza_id}/guardie")
def guardie_della_stanza(stanza_id: int) -> list[Guardia]:
    leggi_stanza(stanza_id)   # il 404, se la stanza non c'è
    return [g for g in guardie.values() if g.stanza_id == stanza_id]


# ============================================================ LIVELLO 5 (+ extra: 409)
@app.post("/ospiti", status_code=status.HTTP_201_CREATED)
def nuovo_ospite(dati: OspiteNuovo) -> Ospite:
    for ospite in ospiti.values():
        if ospite.nome == dati.nome:
            raise HTTPException(status_code=409, detail="Nome già in lista")
    ospite = Ospite(id=prossimo_id(ospiti), nome=dati.nome, professione=dati.professione)
    ospiti[ospite.id] = ospite
    return ospite


# ============================================================ LIVELLO 6
def trova_guardia(guardia_id: int) -> Guardia:
    guardia = guardie.get(guardia_id)
    if guardia is None:
        raise HTTPException(status_code=404, detail="Guardia non trovata")
    return guardia


@app.put("/guardie/{guardia_id}")
def sostituisci_guardia(guardia_id: int, dati: GuardiaNuova) -> Guardia:
    trova_guardia(guardia_id)
    guardia = Guardia(id=guardia_id, **dati.model_dump())
    guardie[guardia_id] = guardia
    return guardia


# ============================================================ LIVELLO 7
@app.delete("/telecamere/{telecamera_id}", status_code=status.HTTP_204_NO_CONTENT)
def spegni_telecamera(telecamera_id: int) -> None:
    if telecamera_id not in telecamere:
        raise HTTPException(status_code=404, detail="Telecamera non trovata")
    del telecamere[telecamera_id]


# ============================================================ EXTRA: guardie per turno
@app.get("/guardie")
def lista_guardie(turno: str | None = None) -> list[Guardia]:
    return [g for g in guardie.values() if turno is None or g.turno == turno]


# ============================================================ BONUS: PATCH
@app.patch("/guardie/{guardia_id}")
def modifica_guardia(guardia_id: int, dati: GuardiaModifica) -> Guardia:
    guardia = trova_guardia(guardia_id)
    cambiati = dati.model_dump(exclude_unset=True)   # solo i campi che il client ha mandato
    guardia = guardia.model_copy(update=cambiati)
    guardie[guardia_id] = guardia
    return guardia
