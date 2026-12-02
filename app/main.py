from fastapi import FastAPI

from app import models  # noqa: F401  (precisa ser importado para a tabela existir)
from app.database import Base, engine
from app.routers import servicos

# cria as tabelas no banco, se ainda não existirem
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Service Monitor API", version="0.1.0")
app.include_router(servicos.router)


@app.get("/health")
def health():
    return {"status": "ok"}

#Comando para rodar: uvicorn app.main:app --reload 
#Rodar e entrar na rota /docs
# Ao criar uma rota em post, use como exemplo : {"nome": "Meu site", "url": "https://example.com"}