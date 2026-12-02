def riga_acquisto(prodotto: str, prezzo: float, quantita: int) -> str:
    totale = prezzo * quantita
    return f"{prodotto.lower()} x{quantita}: {totale:.2f} galeoni"
