SUFFICIENZA = 6


def insufficienti(voti: list[int]) -> list[int]:
    risultato = []
    for voto in voti:
        if voto < SUFFICIENZA:
            risultato.append(voto)
    return risultato
