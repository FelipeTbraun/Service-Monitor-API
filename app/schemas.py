from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, HttpUrl


class ServicoCreate(BaseModel):
    nome: str = Field(min_length=1, max_length=100)
    url: HttpUrl
    intervalo_segundos: int = Field(default=60, ge=30, le=3600)


class ServicoOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nome: str
    url: str
    intervalo_segundos: int
    ativo: bool


class ChecagemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    servico_id: int
    verificado_em: datetime
    ok: bool
    status_code: int | None
    tempo_ms: int | None
    erro: str | None