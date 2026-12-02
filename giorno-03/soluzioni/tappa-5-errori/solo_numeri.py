def solo_numeri(valori: list[str]) -> list[float]:
    numeri = []
    for valore in valori:
        try:
            numeri.append(float(valore))
        except ValueError:
            continue
    return numeri
