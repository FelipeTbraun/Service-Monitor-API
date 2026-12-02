from datetime import datetime

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Servico(Base):
    __tablename__ = "servicos"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(100))
    url: Mapped[str] = mapped_column(String(2048))
    intervalo_segundos: Mapped[int] = mapped_column(default=60)
    ativo: Mapped[bool] = mapped_column(default=True)
    criado_em: Mapped[datetime] = mapped_column(default=datetime.now)


class Checagem(Base):
    __tablename__ = "checagens"

    id: Mapped[int] = mapped_column(primary_key=True)
    servico_id: Mapped[int] = mapped_column(ForeignKey("servicos.id"))
    verificado_em: Mapped[datetime] = mapped_column(default=datetime.now)
    ok: Mapped[bool]
    status_code: Mapped[int | None] = mapped_column(default=None)
    tempo_ms: Mapped[int | None] = mapped_column(default=None)
    erro: Mapped[str | None] = mapped_column(String(300), default=None)