"""IL BIGLIETTO · scritto insieme, dal vivo (versione finale, passi 4 e 5).

Si prova con:  python3 biglietto.py
"""
from datetime import datetime, timedelta, timezone

import jwt

SECRET_KEY = "solo-per-la-prova"     # in Wonka sta nel .env


def crea_biglietto(bambino_id: int) -> str:
    scadenza = datetime.now(timezone.utc) + timedelta(minutes=30)
    dati = {"sub": str(bambino_id), "exp": scadenza}
    return jwt.encode(dati, SECRET_KEY, algorithm="HS256")


if __name__ == "__main__":
    biglietto = crea_biglietto(1)
    print(biglietto)
    print(jwt.decode(biglietto, SECRET_KEY, algorithms=["HS256"]))

    adesso = datetime.now(timezone.utc)
    falso = jwt.encode({"sub": "2", "exp": adesso + timedelta(minutes=30)},
                       "chiave-sbagliata", algorithm="HS256")
    scaduto = jwt.encode({"sub": "1", "exp": adesso - timedelta(minutes=1)},
                         SECRET_KEY, algorithm="HS256")

    for prova in [falso, scaduto]:
        try:
            jwt.decode(prova, SECRET_KEY, algorithms=["HS256"])
        except jwt.InvalidTokenError as errore:
            print("Respinto:", errore)
