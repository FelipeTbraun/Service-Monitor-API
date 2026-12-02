from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.checker import checar_url
from app.database import get_db
from app.models import Checagem, Servico
from app.schemas import ChecagemOut, ServicoCreate, ServicoOut

router = APIRouter(prefix="/servicos", tags=["serviços"])


@router.post("", response_model=ServicoOut, status_code=201)
def criar_servico(dados: ServicoCreate, db: Session = Depends(get_db)):
    servico = Servico(
        nome=dados.nome,
        url=str(dados.url),
        intervalo_segundos=dados.intervalo_segundos,
    )
    db.add(servico)
    db.commit()
    db.refresh(servico)
    return servico


@router.get("", response_model=list[ServicoOut])
def listar_servicos(db: Session = Depends(get_db)):
    return db.scalars(select(Servico).order_by(Servico.id)).all()


@router.post("/{servico_id}/checar", response_model=ChecagemOut, status_code=201)
def checar_servico(servico_id: int, db: Session = Depends(get_db)):
    servico = db.get(Servico, servico_id)
    if servico is None:
        raise HTTPException(status_code=404, detail="Serviço não encontrado")

    resultado = checar_url(servico.url)
    checagem = Checagem(servico_id=servico.id, **resultado)
    db.add(checagem)
    db.commit()
    db.refresh(checagem)
    return checagem


@router.get("/{servico_id}/historico", response_model=list[ChecagemOut])
def historico_servico(servico_id: int, db: Session = Depends(get_db)):
    if db.get(Servico, servico_id) is None:
        raise HTTPException(status_code=404, detail="Serviço não encontrado")

    consulta = (
        select(Checagem)
        .where(Checagem.servico_id == servico_id)
        .order_by(Checagem.id.desc())
        .limit(20)
    )
    return db.scalars(consulta).all()