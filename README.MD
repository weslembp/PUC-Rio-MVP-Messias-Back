# Messias MVP - Sistema MES (Manufacturing Execution System)

Backend de um sistema MES (Manufacturing Execution System) desenvolvido como MVP para gerenciamento de produção industrial, focado no cadastro de produtos e controle de ordens de produção.

## 📋 Sobre o Projeto

O Messias é um sistema para controle e execução de manufatura que permite:
- Cadastrar e gerenciar produtos (cadastro mestre)
- Criar e acompanhar ordens de produção
- Vincular ordens de produção a produtos específicos
- Monitorar status de produção

## 🚀 Tecnologias Utilizadas

- **Flask** - Framework web
- **Flask-OpenAPI3** - Documentação automática de API (Swagger/ReDoc/RapiDoc)
- **SQLAlchemy** - ORM para banco de dados
- **SQLite** - Banco de dados
- **Pydantic** - Validação de dados
- **Flask-CORS** - Controle de acesso cross-origin

## 📁 Estrutura do Projeto

```
.
├── app.py                    # Aplicação principal com rotas da API
├── model/
│   ├── __init__.py          # Configuração do banco de dados
│   ├── base.py              # Base declarativa do SQLAlchemy
│   ├── produto.py           # Modelo de Produto
│   └── ordem_producao.py    # Modelo de Ordem de Produção
├── schemas/
│   ├── __init__.py          # Exportação dos schemas
│   ├── produto.py           # Schemas de Produto
│   ├── ordem_producao.py    # Schemas de Ordem de Produção
│   └── error.py             # Schema de erro
├── logger.py                # Configuração de logs
└── database/                # Diretório do banco de dados SQLite
```

## 🗄️ Modelo de Dados

### Produto
- **id** (PK): Identificador único
- **nome**: Nome do produto (único)
- **marca**: Marca do produto
- **descricao**: Descrição do produto
- **data_insercao**: Data de cadastro
- **ordens_producao**: Relacionamento 1:N com ordens de produção

### Ordem de Produção
- **id** (PK): Identificador único
- **produto_id** (FK): Referência ao produto
- **quantidade_prevista**: Quantidade a ser produzida
- **status**: Status da ordem (PENDENTE, EM_PRODUCAO, CONCLUIDA, etc.)
- **data_criacao**: Data de criação da ordem

## 🔌 Endpoints da API

### Produtos

#### `POST /produto`
Adiciona um novo produto ao cadastro mestre.

#### `GET /produtos`
Lista todos os produtos cadastrados.

#### `DELETE /produto?nome={nome}`
Remove um produto pelo nome.

### Ordens de Produção

#### `POST /ordem_producao`
Cria uma nova ordem de produção para um produto existente.

#### `GET /ordens_producao`
Lista todas as ordens de produção com informações do produto.

## ⚙️ Instalação e Execução

### Pré-requisitos
- Python 3.8+
- pip

### Instalação

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd messias-mvp
```

2. Crie um ambiente virtual:
```bash
python -m venv venv
venv\Scripts\activate
```

3. Instale as dependências:
```bash
pip install flask-openapi3 flask-cors sqlalchemy sqlalchemy-utils pydantic
```

### Executando a Aplicação

```bash
python app.py
```

A API estará disponível em `http://localhost:5000`

## 📚 Documentação da API

Após iniciar a aplicação, acesse:

- **Swagger UI**: `http://localhost:5000/openapi`
- **ReDoc**: `http://localhost:5000/openapi/redoc`
- **RapiDoc**: `http://localhost:5000/openapi/rapidoc`

## 🔒 Validações e Regras de Negócio

- Nomes de produtos devem ser únicos
- Não é possível criar uma ordem de produção para um produto inexistente
- A remoção de um produto remove em cascata todas as suas ordens de produção
- Todas as ordens são criadas com status "PENDENTE" por padrão

## 📝 Logs

O sistema registra todas as operações importantes através do módulo `logger`, facilitando o debug e monitoramento.

**Desenvolvido como MVP para sistema MES de controle de produção industrial**