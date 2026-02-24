from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Conexão com o banco (troca senha se precisar)
engine = create_engine("mysql+pymysql://root:ricardo123@localhost/formula1")

Base = declarative_base()

# Criando sessão
Session = sessionmaker(bind=engine)
local_session = Session()


# Modelo da tabela pilotos
class Pilotos(Base):
    __tablename__ = "pilotos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    numero = Column(Integer, nullable=False)
    equipe = Column(String(100), nullable=False)
    pais = Column(String(50))
    pontos = Column(Integer, default=0)


# Criar tabelas no banco (se não existirem)
Base.metadata.create_all(engine)