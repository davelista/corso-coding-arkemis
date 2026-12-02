def prezzo_biglietto(eta: int) -> float:
    if eta <= 5:
        return 0.0
    if eta <= 17:
        return 5.0
    if eta <= 64:
        return 10.0
    return 6.0
