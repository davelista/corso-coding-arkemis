DOMINIO = "hogwarts.it"


def indirizzo_gufo(nome: str, cognome: str) -> str:
    nome_pulito = nome.replace(" ", "").lower()
    cognome_pulito = cognome.replace(" ", "").lower()
    return f"{nome_pulito}.{cognome_pulito}@{DOMINIO}"
