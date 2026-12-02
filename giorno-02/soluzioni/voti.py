"""Registro voti: medie per studente, insufficienti e migliore della classe."""
import sys

VOTO_MINIMO = 1
VOTO_MASSIMO = 10
SUFFICIENZA = 6
DECIMALI = 2


def leggi_voti(percorso: str) -> dict[str, list[float]]:
    """Legge il CSV studente,materia,voto e raggruppa i voti validi per studente."""
    voti_per_studente: dict[str, list[float]] = {}
    with open(percorso) as file:
        righe = file.readlines()[1:]  # la prima riga è l'intestazione
    for riga in righe:
        riga = riga.strip()
        if not riga:
            continue
        campi = riga.split(",")
        # lo studente entra nel registro anche se nessun suo voto è valido:
        # così nel report compare con "n.d." invece di sparire
        voti = voti_per_studente.setdefault(campi[0], [])
        try:
            voto = float(campi[2])
        except (IndexError, ValueError):
            print(f"Riga ignorata: {riga}", file=sys.stderr)
            continue
        # i voti fuori scala sono errori di battitura: non entrano nella media
        if VOTO_MINIMO <= voto <= VOTO_MASSIMO:
            voti.append(voto)
    return voti_per_studente


def media(voti: list[float]) -> float:
    return sum(voti) / len(voti)


def calcola_medie(voti_per_studente: dict[str, list[float]]) -> dict[str, float]:
    """Media di ogni studente che ha almeno un voto valido."""
    return {studente: media(voti) for studente, voti in voti_per_studente.items() if voti}


def migliore(medie: dict[str, float]) -> str | None:
    """Lo studente con la media più alta; a parità vince il primo in ordine alfabetico."""
    if not medie:
        return None
    return max(sorted(medie), key=lambda studente: medie[studente])


def stampa_medie(voti_per_studente: dict[str, list[float]]) -> None:
    print("MEDIE")
    for studente in sorted(voti_per_studente):
        voti = voti_per_studente[studente]
        if voti:
            print(f"{studente}: {round(media(voti), DECIMALI)} ({len(voti)} voti)")
        else:
            print(f"{studente}: n.d.")


def stampa_insufficienti(medie: dict[str, float]) -> None:
    print("INSUFFICIENTI")
    insufficienti = [studente for studente in sorted(medie) if medie[studente] < SUFFICIENZA]
    for studente in insufficienti:
        print(f"- {studente} {round(medie[studente], DECIMALI)}")
    if not insufficienti:
        print("nessuno")


def stampa_migliore(medie: dict[str, float]) -> None:
    print("MIGLIORE")
    studente = migliore(medie)
    if studente is None:
        print("nessuno")
    else:
        print(f"{studente} {round(medie[studente], DECIMALI)}")


def main() -> None:
    voti_per_studente = leggi_voti(sys.argv[1])
    medie = calcola_medie(voti_per_studente)
    stampa_medie(voti_per_studente)
    stampa_insufficienti(medie)
    stampa_migliore(medie)


if __name__ == "__main__":
    main()
