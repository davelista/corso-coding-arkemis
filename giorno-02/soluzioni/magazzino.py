"""Magazzino: quali prodotti riordinare, quanti pezzi e con quale urgenza."""
import math
import sys
from typing import NamedTuple

MOLTIPLICATORE_SCORTA = 2  # si riordina fino al doppio della soglia
LOTTO = 10                 # il fornitore vende solo multipli di 10 pezzi
GIORNI_URGENZA = 3         # sotto i 3 giorni di copertura il riordino è urgente


class Prodotto(NamedTuple):
    codice: str
    nome: str
    scorta: int
    soglia: int
    consumo_giornaliero: int


def leggi_prodotti(percorso: str) -> list[Prodotto]:
    prodotti = []
    with open(percorso) as file:
        righe = file.readlines()[1:]
    for riga in righe:
        campi = riga.strip().split(",")
        try:
            prodotti.append(Prodotto(campi[0], campi[1], int(campi[2]), int(campi[3]), int(campi[4])))
        except (IndexError, ValueError):
            print(f"Riga ignorata: {riga.strip()}", file=sys.stderr)
    return prodotti


def quantita_da_ordinare(prodotto: Prodotto) -> int:
    mancanti = prodotto.soglia * MOLTIPLICATORE_SCORTA - prodotto.scorta
    return math.ceil(mancanti / LOTTO) * LOTTO


def giorni_di_copertura(prodotto: Prodotto) -> int:
    if prodotto.consumo_giornaliero <= 0:
        raise ValueError(f"{prodotto.codice}: il consumo giornaliero deve essere positivo")
    return prodotto.scorta // prodotto.consumo_giornaliero


def descrivi_riordino(prodotto: Prodotto) -> str:
    giorni = giorni_di_copertura(prodotto)
    urgenza = f"URGENTE: {giorni} giorni" if giorni < GIORNI_URGENZA else f"{giorni} giorni"
    return (
        f"{prodotto.codice} {prodotto.nome}: scorta {prodotto.scorta}, soglia {prodotto.soglia}, "
        f"ordina {quantita_da_ordinare(prodotto)} ({urgenza})"
    )


def main() -> None:
    prodotti = leggi_prodotti(sys.argv[1])
    da_riordinare = [p for p in prodotti if p.scorta < p.soglia]
    print("DA RIORDINARE")
    if not da_riordinare:
        print("niente")
    for prodotto in da_riordinare:
        print(f"- {descrivi_riordino(prodotto)}")
    print(f"SCORTA SUFFICIENTE: {len(prodotti) - len(da_riordinare)} prodotti")


if __name__ == "__main__":
    main()
