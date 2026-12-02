def totale_ordine(menu: dict[str, float], ordine: dict[str, int]) -> float:
    totale = 0
    for piatto, quantita in ordine.items():
        if piatto in menu:
            totale = totale + menu[piatto] * quantita
    return totale
