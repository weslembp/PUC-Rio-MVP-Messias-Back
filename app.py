from flask_openapi3 import OpenAPI, Info, Tag
from flask import redirect, request, send_from_directory
from urllib.parse import unquote
from sqlalchemy.exc import IntegrityError
from sqlalchemy import func 
from model import Session, Produto, OrdemDeProducao 
from logger import logger
from schemas import * 
from flask_cors import CORS

info = Info(title="Messias API", version="1.0.0")
app = OpenAPI(__name__, info=info)
CORS(app)

home_tag = Tag(name="Documentação", description="Seleção de documentação: Swagger, Redoc ou RapiDoc")
produto_tag = Tag(name="Produto", description="Adição, visualização, edição e remoção de Produtos (Cadastro Mestre)")
ordem_producao_tag = Tag(name="OrdemDeProducao", description="Criação e gerenciamento de Ordens de Produção (OP)")


@app.get('/', tags=[home_tag])
def home():
    """Redireciona para /openapi.
    """
    return redirect('/openapi')


@app.get('/ordens_producao', tags=[ordem_producao_tag],
        responses={"200": ListagemOrdensSchema, "404": ErrorSchema})
def get_ordens_producao():
    """Lista as Ordens de Produção cadastradas (GET), incluindo o nome do Produto."""
    logger.debug(f"Coletando ordens de produção...")
    session = Session()
    ordens_com_nome = session.query(OrdemDeProducao, Produto.nome.label("nome")).\
         join(Produto, OrdemDeProducao.produto_id == Produto.id).all()
    session.close()

    if not ordens_com_nome:
     return {"ordens": []}, 200
    else:
         return apresenta_ordens_producao_com_nome(ordens_com_nome), 200


@app.post('/produto', tags=[produto_tag],
          responses={"200": ProdutoViewSchema, "409": ErrorSchema, "400": ErrorSchema})
def add_produto(form: ProdutoSchema):
    """Adiciona um novo Produto à base de dados (POST).
    """

    logger.debug(f"BODY cru no POST /produto: {request.get_data()}")
    logger.debug(f"JSON recebido no POST /produto: {form.model_dump()}")
    produto = Produto(
        nome=form.nome,
        marca=form.marca,     
        descricao=form.descricao 
    )
    logger.debug(f"Adicionando produto de nome: '{produto.nome}'")
    try:
        session = Session()
        session.add(produto)
        session.commit()
        logger.debug(f"Adicionado produto de nome: '{produto.nome}'")
        return apresenta_produto(produto), 200

    except IntegrityError as e:
        error_msg = "Produto de mesmo nome já salvo na base :/"
        logger.warning(f"Erro ao adicionar produto '{produto.nome}', {error_msg}")
        return {"mesage": error_msg}, 409

    except Exception as e:
        error_msg = f"Não foi possível salvar novo produto: {e}"
        logger.warning(f"Erro ao adicionar produto '{produto.nome}', {error_msg}")
        return {"mesage": error_msg}, 400
    finally:
        session.close()


@app.get('/produtos', tags=[produto_tag],
         responses={"200": ListagemProdutosSchema, "404": ErrorSchema})
def get_produtos():
    """Faz a busca por todos os Produtos cadastrados (GET).

    Retorna uma listagem simplificada de produtos.
    """
    logger.debug(f"Coletando produtos ")
    session = Session()
    produtos = session.query(Produto).all()
    session.close()

    if not produtos:
        return {"produtos": []}, 200
    else:
        logger.debug(f"Retornando {len(produtos)} produtos")
        return apresenta_produtos(produtos), 200


@app.delete('/produto', tags=[produto_tag],
            responses={"200": ProdutoDelSchema, "404": ErrorSchema})
def del_produto(query: ProdutoBuscaSchema):
    """Deleta um Produto a partir do nome informado (DELETE).

    Retorna uma mensagem de confirmação.
    """
    produto_nome = unquote(unquote(query.nome)) 
    logger.debug(f"Deletando produto de nome: #{produto_nome}")
    session = Session()
    count = session.query(Produto).filter(Produto.nome == produto_nome).delete()
    session.commit()
    session.close()

    if count:
        logger.debug(f"Deletado produto de nome: #{produto_nome}")
        return {"mesage": "Produto removido", "nome": produto_nome}
    else:
        error_msg = "Produto não encontrado na base :/"
        logger.warning(f"Erro ao deletar produto #'{produto_nome}', {error_msg}")
        return {"mesage": error_msg}, 404


@app.post('/ordem_producao', tags=[ordem_producao_tag],
          responses={"200": OrdemDeProducaoViewSchema, "404": ErrorSchema, "400": ErrorSchema})
def add_ordem_producao(form: OrdemDeProducaoSchema):
    """Cria uma nova Ordem de Produção para um Produto cadastrado (POST).

    Retorna uma representação da Ordem de Produção criada.
    """
    produto_id = form.produto_id
    nova_op = OrdemDeProducao(
        produto_id=produto_id,
        quantidade_prevista=form.quantidade_prevista
    )
    logger.debug(f"Adicionando Ordem de Produção para o Produto ID: #{produto_id}")

    try:
        session = Session()
        produto = session.query(Produto).filter(Produto.id == produto_id).first()

        if not produto:
            session.close()
            error_msg = f"Produto com ID '{produto_id}' não encontrado na base. OP não criada."
            logger.warning(f"Erro ao adicionar OP ao produto '{produto_id}', {error_msg}")
            return {"mesage": error_msg}, 404

        session.add(nova_op)
        session.commit()

        logger.debug(f"Adicionada Ordem de Produção ID #{nova_op.id} ao Produto ID #{produto_id}")
        return apresenta_ordem_producao(nova_op), 200

    except Exception as e:
        session.rollback()
        error_msg = f"Não foi possível criar a Ordem de Produção: {e}"
        logger.error(f"Erro ao adicionar OP ao produto '{produto_id}', {error_msg}")
        return {"mesage": error_msg}, 400
    finally:
        session.close()
