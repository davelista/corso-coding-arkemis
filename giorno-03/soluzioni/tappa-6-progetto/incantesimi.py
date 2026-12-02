def expelliarmus(punti: int) -> int:
    punti = punti - 10
    if punti < 0:
        punti = 0
    return punti


def stupeficium(punti: int) -> int:
    punti = punti - 20
    if punti < 0:
        punti = 0
    return punti


def petrificus_totalus(punti: int) -> int:
    punti = punti - 30
    if punti < 0:
        punti = 0
    return punti


def lancia(incantesimo: str, punti: int) -> int:
    if incantesimo == "expelliarmus":
        return expelliarmus(punti)
    if incantesimo == "stupeficium":
        return stupeficium(punti)
    if incantesimo == "petrificus totalus":
        return petrificus_totalus(punti)
    return punti
