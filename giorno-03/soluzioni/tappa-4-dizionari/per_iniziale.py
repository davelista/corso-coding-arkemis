def per_iniziale(nomi: list[str]) -> dict[str, list[str]]:
    rubrica = {}
    for nome in nomi:
        iniziale = nome[0].upper()
        if iniziale not in rubrica:
            rubrica[iniziale] = []
        rubrica[iniziale].append(nome)
    return rubrica
