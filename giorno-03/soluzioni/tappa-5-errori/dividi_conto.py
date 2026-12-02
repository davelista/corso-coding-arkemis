def dividi_conto(totale: float, persone: int) -> float:
    if persone <= 0:
        raise ValueError("Serve almeno una persona per dividere il conto")
    return round(totale / persone, 2)
