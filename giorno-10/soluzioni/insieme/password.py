"""LE PASSWORD · scritto insieme, dal vivo (versione finale, passo 2).

Si prova con:  python3 password.py

Il passo 1 (l'impronta senza sale) era:

    def impronta(password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()

Il passo 3 (come nella realtà) è wonka/sicurezza.py: pwdlib, con argon2.
"""
import hashlib
import secrets


def calcola_hash(password: str) -> str:
    sale = secrets.token_hex(8)
    impronta = hashlib.sha256((sale + password).encode()).hexdigest()
    return f"{sale}${impronta}"


def password_giusta(password: str, salvata: str) -> bool:
    sale, impronta = salvata.split("$")
    rifatta = hashlib.sha256((sale + password).encode()).hexdigest()
    return rifatta == impronta


salvata = calcola_hash("cioccolato")
print(salvata)
print(calcola_hash("cioccolato"))                  # diversa ogni volta: il sale
print(password_giusta("cioccolato", salvata))      # True
print(password_giusta("caramella", salvata))       # False
