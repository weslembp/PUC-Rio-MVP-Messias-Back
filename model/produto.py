from sqlalchemy import Column, String, Integer, DateTime, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from typing import Union

from  model import Base

class Produto(Base):
    __tablename__ = 'produto'

    id = Column("pk_produto", Integer, primary_key=True)
    nome = Column(String(140), unique=True)
    marca = Column(String(80))
    descricao = Column(String(180))
    data_insercao = Column(DateTime, default=datetime.now())
    ordens_producao = relationship("OrdemDeProducao", cascade="all, delete-orphan", back_populates="produto_rel")

    def __init__(self, nome:str, marca:str, descricao:str, # Campos alterados
                 data_insercao:Union[DateTime, None] = None):
        """
        Cria um Produto (Cadastro Mestre)
        
        Arguments:
            nome: nome do produto.
            marca: marca do produto.
            descricao: breve descrição do produto.
            data_insercao: data de quando o produto foi inserido à base.
        """
        self.nome = nome
        self.marca = marca      
        self.descricao = descricao

        if data_insercao:
            self.data_insercao = data_insercao

