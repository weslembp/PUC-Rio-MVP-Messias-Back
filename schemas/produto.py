from pydantic import BaseModel
from typing import Optional, List
from model.produto import Produto
from schemas.ordem_producao import OrdemDeProducaoViewSchema 

class ProdutoSchema(BaseModel):
    """ Define como um novo produto a ser inserido/atualizado deve ser representado (POST e PUT) """
    nome: str
    marca: str
    descricao: str
    
class ProdutoBuscaSchema(BaseModel):
    """ Define como deve ser a estrutura que representa a busca por um Produto (pelo nome). """
    nome: str

class ListagemProdutosSchema(BaseModel):
    """ Define como uma listagem de Produtos será retornada (GET /produtos). """
    produtos: List[ProdutoSchema] 

class ProdutoViewSchema(BaseModel):
    """ Define como um Produto será retornado, incluindo suas Ordens de Produção (GET /produto). """
    id: int = 1
    nome: str = "Produto A"
    marca: str = "Marca X"      
    descricao: str = "Descrição do Produto" 
    data_cadastro: str = "20/11/2023 09:00:00"
    total_ordens: int = 1
    ordens_producao: List[OrdemDeProducaoViewSchema] 

class ProdutoDelSchema(BaseModel):
    """ Define como deve ser a estrutura do dado retornado após a remoção (DELETE). """
    mesage: str
    nome: str

def apresenta_produtos(produtos: List[Produto]):
    """ Retorna uma representação da listagem de produtos (versão simplificada para lista). """
    result = []
    for produto in produtos:
        result.append({
            "id": produto.id,
            "nome": produto.nome,
            "marca": produto.marca,     
            "descricao": produto.descricao 
        })
    return {"produtos": result}

def apresenta_produto(produto: Produto):
    """ Retorna uma representação completa do produto, incluindo suas Ordens de Produção. """
    from schemas.ordem_producao import apresenta_ordem_producao
    
    ordens_list = []
    for op in produto.ordens_producao:
        ordens_list.append(apresenta_ordem_producao(op))    
    return {
        "id": produto.id,
        "nome": produto.nome,
        "marca": produto.marca,
        "descricao": produto.descricao,
        "data_cadastro": produto.data_insercao.strftime('%d/%m/%Y %H:%M:%S'),
        "total_ordens": len(produto.ordens_producao),
        "ordens_producao": ordens_list
    }