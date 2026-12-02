def giudizio(voto: int) -> str:
    if voto < 1 or voto > 10:
        return "voto non valido"
    if voto <= 5:
        return "insufficiente"
    if voto == 6:
        return "sufficiente"
    if voto <= 8:
        return "buono"
    return "ottimo"
