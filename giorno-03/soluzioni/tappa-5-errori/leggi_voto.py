VOTO_MINIMO = 1
VOTO_MASSIMO = 10


def leggi_voto(testo: str) -> int:
    voto = int(testo.strip())  # se non è un numero, int() solleva già ValueError
    if voto < VOTO_MINIMO or voto > VOTO_MASSIMO:
        raise ValueError(f"Voto fuori scala: {voto}")
    return voto
