"""Iscrizione: controlla username, email e password di ogni riga del CSV."""
import sys

USERNAME_MIN = 3
USERNAME_MAX = 15
PASSWORD_MIN = 8


def errori_username(username: str, gia_iscritti: set[str]) -> list[str]:
    errori = []
    if len(username) < USERNAME_MIN:
        errori.append("username troppo corto")
    if len(username) > USERNAME_MAX:
        errori.append("username troppo lungo")
    if not all(carattere.isalnum() or carattere == "_" for carattere in username):
        errori.append("username con caratteri non ammessi")
    # "Mario" e "mario" sono lo stesso utente
    if username.lower() in gia_iscritti:
        errori.append("username già usato")
    return errori


def email_valida(email: str) -> bool:
    if email.count("@") != 1:
        return False
    dominio = email.split("@")[1]
    return "." in dominio


def errori_password(password: str, username: str) -> list[str]:
    errori = []
    if len(password) < PASSWORD_MIN:
        errori.append("password troppo corta")
    if not any(carattere.isdigit() for carattere in password):
        errori.append("password senza numeri")
    if username.lower() in password.lower():
        errori.append("password contiene lo username")
    return errori


def controlla_utente(username: str, email: str, password: str, gia_iscritti: set[str]) -> list[str]:
    errori = errori_username(username, gia_iscritti)
    if not email_valida(email):
        errori.append("email non valida")
    errori += errori_password(password, username)
    return errori


def main() -> None:
    with open(sys.argv[1]) as file:
        righe = file.read().splitlines()
    gia_iscritti: set[str] = set()
    controllati = 0
    for numero_riga, riga in enumerate(righe[1:], start=2):
        try:
            username, email, password = riga.split(",")
        except ValueError:
            print(f"Riga {numero_riga} ignorata: servono 3 campi", file=sys.stderr)
            continue
        controllati += 1
        errori = controlla_utente(username, email, password, gia_iscritti)
        if errori:
            print(f"riga {numero_riga} {username}: {'; '.join(errori)}")
        else:
            print(f"riga {numero_riga} {username}: OK")
            gia_iscritti.add(username.lower())
    print(f"Iscritti: {len(gia_iscritti)} su {controllati}")


if __name__ == "__main__":
    main()
