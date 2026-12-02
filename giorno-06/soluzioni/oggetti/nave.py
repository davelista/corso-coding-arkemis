"""PALESTRA · Una nave, come oggetto. Versione completa per il docente."""


class Nave:
    def __init__(self, nome: str, capitano: str, cannoni: int) -> None:
        self.nome = nome
        self.capitano = capitano
        self.cannoni = cannoni
        self.bottino = 0

    def descrivi(self) -> str:
        return f"{self.nome}, {self.cannoni} cannoni"

    def arrembaggio(self, dobloni: int) -> None:
        self.bottino = self.bottino + dobloni

    def perde_cannoni(self, quanti: int) -> None:
        self.cannoni = max(0, self.cannoni - quanti)

    def e_pericolosa(self) -> bool:
        return self.cannoni > 30
