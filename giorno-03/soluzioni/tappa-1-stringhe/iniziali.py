def iniziali(nome: str, cognome: str) -> str:
    prima = nome.strip()[0].upper()
    seconda = cognome.strip()[0].upper()
    return f"{prima}.{seconda}."
