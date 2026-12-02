TITOLO = "CLUB DEI DUELLANTI"


def annuncia(punti: dict[str, int]) -> str:
    righe = [TITOLO]
    for mago in sorted(punti):
        righe.append(f"{mago}: {punti[mago]} punti")
    piu_punti = max(punti.values())
    primi = [mago for mago in sorted(punti) if punti[mago] == piu_punti]
    if len(primi) == 1:
        righe.append(f"VINCE: {primi[0]}")
    else:
        righe.append("PAREGGIO")
    return "\n".join(righe)
