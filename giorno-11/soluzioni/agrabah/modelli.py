"""Le tabelle di Agrabah, viste da Python. LA SOLUZIONE."""
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class TesoroDB(Base):
    __tablename__ = "tesori"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]
    valore: Mapped[int]
    maledetto: Mapped[bool] = mapped_column(default=False)    # se non lo dite voi, vale False


# ============================================================ LIVELLO 3 · PadroneDB
class PadroneDB(Base):
    __tablename__ = "padroni"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(unique=True)        # UNIQUE: due padroni con lo stesso username? No
    nome: Mapped[str]
    password_hash: Mapped[str]                                # l'impronta, mai la password
    ruolo: Mapped[str] = mapped_column(default="padrone")     # livello 6: "padrone" oppure "genio"


# ============================================================ LIVELLO 5 · DesiderioDB
class DesiderioDB(Base):
    __tablename__ = "desideri"

    id: Mapped[int] = mapped_column(primary_key=True)
    testo: Mapped[str]
    esaudito: Mapped[bool] = mapped_column(default=False)
    padrone_id: Mapped[int]                                   # di chi è il desiderio
