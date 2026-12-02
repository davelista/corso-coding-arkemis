"""Carrello: totale con sconti per quantità, codici sconto e spedizione."""
import sys

QUANTITA_PER_SCONTO = 3
SCONTO_QUANTITA = 0.10
SOGLIA_SPEDIZIONE_GRATIS = 50
COSTO_SPEDIZIONE = 4.90

# codice: spesa minima, sconto fisso in euro, sconto in percentuale
CODICI_SCONTO = {
    "BENVENUTO": {"minimo": 30, "fisso": 5, "percentuale": 0},
    "SCONTO10": {"minimo": 40, "fisso": 0, "percentuale": 0.10},
}


def leggi_carrello(percorso: str) -> list[tuple[str, float, int]]:
    """Legge il CSV prodotto,prezzo,quantita. Le righe illeggibili vengono saltate."""
    articoli = []
    with open(percorso) as file:
        righe = file.read().split("\n")[1:]
    for riga in righe:
        if riga == "":
            continue
        campi = riga.split(",")
        try:
            articoli.append((campi[0], float(campi[1]), int(campi[2])))
        except (IndexError, ValueError):
            print(f"Riga ignorata: {riga}", file=sys.stderr)
    return articoli


def totale_riga(prezzo: float, quantita: int) -> float:
    importo = prezzo * quantita
    if quantita >= QUANTITA_PER_SCONTO:
        importo *= 1 - SCONTO_QUANTITA
    return importo


def sconto_codice(codice: str, subtotale: float) -> float:
    """Sconto in euro del codice, stampando l'esito. 0 se il codice non si applica."""
    if codice == "":
        return 0
    regola = CODICI_SCONTO.get(codice)
    if regola is None:
        print(f"Codice {codice} sconosciuto")
        return 0
    if subtotale < regola["minimo"]:
        print(f"Codice {codice}: serve una spesa di almeno {regola['minimo']:.2f}")
        return 0
    sconto = regola["fisso"] + subtotale * regola["percentuale"]
    print(f"Codice {codice}: -{sconto:.2f}")
    return sconto


def spedizione(importo: float) -> float:
    return 0 if importo >= SOGLIA_SPEDIZIONE_GRATIS else COSTO_SPEDIZIONE


def main() -> None:
    codice = sys.argv[2] if len(sys.argv) > 2 else ""
    print("CARRELLO")
    subtotale = 0
    for prodotto, prezzo, quantita in leggi_carrello(sys.argv[1]):
        importo = totale_riga(prezzo, quantita)
        etichetta = f" (-{SCONTO_QUANTITA:.0%})" if quantita >= QUANTITA_PER_SCONTO else ""
        print(f"{prodotto} x{quantita}: {importo:.2f}{etichetta}")
        subtotale += importo
    print(f"Subtotale: {subtotale:.2f}")
    scontato = subtotale - sconto_codice(codice, subtotale)
    costo_spedizione = spedizione(scontato)
    print(f"Spedizione: {costo_spedizione:.2f}")
    print(f"Totale: {scontato + costo_spedizione:.2f}")


if __name__ == "__main__":
    main()
