def piu_alta(temperature: list[float]) -> float:
    # Si parte dalla prima, non da 0: con tutte sotto zero 0 vincerebbe sempre.
    massima = temperature[0]
    for temperatura in temperature:
        if temperatura > massima:
            massima = temperatura
    return massima
