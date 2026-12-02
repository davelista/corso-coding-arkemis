def totale(prezzi: list[float]) -> float:
    somma = 0
    for prezzo in prezzi:
        if prezzo > 0:
            somma = somma + prezzo
    return somma
