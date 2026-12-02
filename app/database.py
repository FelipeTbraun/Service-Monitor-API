from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = "sqlite:///./monitor.db"

#Check same thread false - O FastAPI pode usar a conexao em threads diferentes
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
Sessionlocal = sessionmaker(bind=engine, autoflush=False)

class Base(DeclarativeBase):
    """ Classe de todas as tabelas"""


def get_db():
    """Abre uma sessão para requisicao e garante que ela será fechada"""
    db= Sessionlocal()
    try:
        yield db
    finally:
        db.close()


#Tudo que passa fala com o banco passa por esse arquivo antes