"""LA TALPA · versione corretta per il docente (i tre bug sono segnati con # ERA).

Il programma non dà nessun errore: risponde sempre 200. Ma i numeri sono sbagliati.
Tre bug silenziosi, uno per rotta. Si trovano con il debugger, non a occhio.

Avvio con il debugger: vedi DEBUG.md (configurazione «La talpa»), poi F5.
Test:  pytest -v
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="La talpa")


class Pezzo(BaseModel):
    id: int
    nome: str
    valore: int     # in franchi
    stanza: str


refurtiva = [
    Pezzo(id=1, nome="Collana della Regina", valore=500000, stanza="Caveau"),
    Pezzo(id=2, nome="Spilla di smeraldi", valore=42000, stanza="Studio"),
    Pezzo(id=3, nome="Orologio d'oro", valore=8000, stanza="Studio"),
    Pezzo(id=4, nome="Quadro fiammingo", valore=120000, stanza="Galleria"),
    Pezzo(id=5, nome="Tabacchiera d'argento", valore=3000, stanza="Salone"),
]

# La parte di ognuno, in percentuale
quote = {"Lupin": 30, "Grognard": 25, "Victoire": 25, "Le Ballu": 20}


@app.get("/bottino/totale")
def totale() -> dict:
    somma = 0
    for i in range(0, len(refurtiva)):          # ERA range(1, …): saltava la collana
        somma = somma + refurtiva[i].valore
    return {"totale": somma}


@app.get("/bottino/quota/{nome}")
def quota(nome: str) -> dict:
    if nome not in quote:
        raise HTTPException(status_code=404, detail="Complice non trovato")
    tot = totale()["totale"]
    parte = tot * quote[nome] // 100            # ERA // 10: la percentuale è su 100
    return {"nome": nome, "parte": parte}


@app.get("/refurtiva")
def lista_refurtiva(stanza: str | None = None) -> list[Pezzo]:
    if stanza is None:
        return refurtiva
    risultato = []
    for pezzo in refurtiva:
        if pezzo.stanza == stanza:
            risultato.append(pezzo)              # ERA risultato = [pezzo]: sostituiva invece di aggiungere
    return risultato
