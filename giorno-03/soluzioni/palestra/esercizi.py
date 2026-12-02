def pari_o_dispari(numero: int) -> str:
    if numero % 2 == 0:
        return "pari"
    return "dispari"


def inverti(parola: str) -> str:
    return parola[::-1]


def conto_alla_rovescia(partenza: int) -> list[int]:
    numeri = []
    numero = partenza
    while numero > 0:
        numeri.append(numero)
        numero = numero - 1
    return numeri


def tabellina(numero: int) -> list[int]:
    multipli = []
    for volte in range(1, 11):
        multipli.append(numero * volte)
    return multipli


def conta_vocali(testo: str) -> int:
    conteggio = 0
    for lettera in testo.lower():
        if lettera in "aeiou":
            conteggio = conteggio + 1
    return conteggio


def media(numeri: list[float]) -> float:
    if len(numeri) == 0:
        return 0.0
    return sum(numeri) / len(numeri)


def parola_piu_lunga(frase: str) -> str:
    piu_lunga = ""
    for parola in frase.split():
        if len(parola) > len(piu_lunga):
            piu_lunga = parola
    return piu_lunga


def palindromo(frase: str) -> bool:
    pulita = frase.replace(" ", "").lower()
    return pulita == pulita[::-1]


def pizza_pasta(numero: int) -> str:
    if numero % 15 == 0:
        return "pizzapasta"
    if numero % 3 == 0:
        return "pizza"
    if numero % 5 == 0:
        return "pasta"
    return str(numero)


def dopo_le_vendite(magazzino: dict[str, int], vendite: list[str]) -> dict[str, int]:
    rimasti = dict(magazzino)
    for prodotto in vendite:
        rimasti[prodotto] = rimasti[prodotto] - 1
    return rimasti
