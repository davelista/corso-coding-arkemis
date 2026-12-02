def leggi_mosse(percorso: str) -> list[dict]:
    mosse = []
    with open(percorso) as file:
        righe = file.read().splitlines()
    for riga in righe[1:]:
        if riga.strip() == "":
            continue
        turno, mago, bersaglio, incantesimo = riga.split(",")
        mosse.append(
            {
                "turno": int(turno),
                "mago": mago,
                "bersaglio": bersaglio,
                "incantesimo": incantesimo,
            }
        )
    return mosse
