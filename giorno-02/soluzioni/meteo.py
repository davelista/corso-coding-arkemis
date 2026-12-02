"""Report meteo: minime, massime ed escursione per città, più le giornate anomale."""
import sys
from typing import NamedTuple

ESCURSIONE_ANOMALA = 15  # gradi tra minima e massima nella stessa giornata
MASSIMA_ANOMALA = 35     # da questa temperatura la giornata è di caldo estremo


class Giornata(NamedTuple):
    data: str
    citta: str
    minima: float
    massima: float

    @property
    def escursione(self) -> float:
        return self.massima - self.minima


def leggi_giornate(percorso: str) -> list[Giornata]:
    giornate = []
    with open(percorso) as file:
        file.readline()  # intestazione
        for riga in file:
            campi = riga.strip().split(",")
            try:
                giornata = Giornata(campi[0], campi[1], float(campi[2]), float(campi[3]))
            except (IndexError, ValueError):
                print(f"Riga ignorata: {riga.strip()}", file=sys.stderr)
                continue
            # minima più alta della massima: dato sbagliato alla fonte, lo scartiamo
            if giornata.minima > giornata.massima:
                print(f"Riga ignorata, minima > massima: {riga.strip()}", file=sys.stderr)
                continue
            giornate.append(giornata)
    return giornate


def e_anomala(giornata: Giornata) -> bool:
    return giornata.escursione > ESCURSIONE_ANOMALA or giornata.massima >= MASSIMA_ANOMALA


def per_citta(giornate: list[Giornata]) -> dict[str, list[Giornata]]:
    gruppi: dict[str, list[Giornata]] = {}
    for giornata in giornate:
        gruppi.setdefault(giornata.citta, []).append(giornata)
    return gruppi


def stampa_citta(citta: str, giornate: list[Giornata]) -> None:
    # a parità di valore min() e max() tengono la prima giornata in ordine di file
    piu_fredda = min(giornate, key=lambda g: g.minima)
    piu_calda = max(giornate, key=lambda g: g.massima)
    escursione_media = sum(g.escursione for g in giornate) / len(giornate)
    print(citta.upper())
    print(f"  minima: {piu_fredda.minima:.1f} il {piu_fredda.data}")
    print(f"  massima: {piu_calda.massima:.1f} il {piu_calda.data}")
    print(f"  escursione media: {escursione_media:.1f}")


def stampa_anomalie(giornate: list[Giornata]) -> None:
    print("GIORNATE ANOMALE")
    anomale = sorted((g for g in giornate if e_anomala(g)), key=lambda g: (g.data, g.citta))
    if not anomale:
        print("nessuna")
    for g in anomale:
        print(f"- {g.data} {g.citta}: min {g.minima:.1f}, max {g.massima:.1f}")


def main() -> None:
    giornate = leggi_giornate(sys.argv[1])
    gruppi = per_citta(giornate)
    for citta in sorted(gruppi):
        stampa_citta(citta, gruppi[citta])
    stampa_anomalie(giornate)


if __name__ == "__main__":
    main()
