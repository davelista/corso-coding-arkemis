def conta_parole(frase: str) -> dict[str, int]:
    conteggi = {}
    for parola in frase.lower().split():
        if parola in conteggi:
            conteggi[parola] = conteggi[parola] + 1
        else:
            conteggi[parola] = 1
    return conteggi
