from pydantic import BaseModel
from typing import List
from model.ordem_producao import OrdemDeProducao

class OrdemDeProducaoSchema(BaseModel):
    """ Define como uma nova Ordem de Produção (OP) a ser inserida deve ser representada (POST) """
    produto_id: int = 1
    quantidade_prevista: float = 100.0

class OrdemDeProducaoViewSchema(BaseModel):
    """ Define como uma Ordem de Produção será retornada (agora com nome do produto). """
    id: int = 1
    produto_id: int = 1
    produto_nome: str = "Nome do Produto X"
    quantidade_prevista: float = 100.0
    status: str = 'PENDENTE'
    data_criacao: str = "20/11/2023 10:00:00"

class ListagemOrdensSchema(BaseModel):
    """ Define como uma listagem de Ordens de Produção será retornada. """
    ordens: List[OrdemDeProducaoViewSchema]

def apresenta_ordem_producao(ordem: OrdemDeProducao):
    """ Retorna a representação de uma Ordem de Produção. """
    return {
        "id": ordem.id,
        "produto_id": ordem.produto_id,
        "quantidade_prevista": ordem.quantidade_prevista,
        "status": ordem.status,
        "data_criacao": ordem.data_criacao.strftime('%d/%m/%Y %H:%M:%S')
    }

def apresenta_ordem_producao_com_nome(ordem_obj, nome_produto: str):
    """ Retorna a representação de uma Ordem de Produção (com o nome do produto). """
    return {
        "id": ordem_obj.id,
        "produto_id": ordem_obj.produto_id,
        "produto_nome": nome_produto, 
        "quantidade_prevista": ordem_obj.quantidade_prevista,
        "status": ordem_obj.status,
        "data_criacao": ordem_obj.data_criacao.strftime("%d/%m/%Y %H:%M:%S") 
    }

def apresenta_ordens_producao_com_nome(ordens_com_nome):
    """ Retorna uma representação da listagem de ordens de produção (resultados do JOIN). """
    result = []
    for ordem_obj, nome_produto in ordens_com_nome: 
        result.append(apresenta_ordem_producao_com_nome(ordem_obj, nome_produto))
        
    return {"ordens": result}