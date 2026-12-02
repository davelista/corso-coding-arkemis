SOGLIA_GRATIS = 50
COSTO_NORMALE = 4.9
SUPPLEMENTO_EXPRESS = 7.0


def spedizione(totale: float, express: bool) -> float:
    if totale < SOGLIA_GRATIS:
        costo = COSTO_NORMALE
    else:
        costo = 0.0
    if express:
        costo = costo + SUPPLEMENTO_EXPRESS
    return costo
