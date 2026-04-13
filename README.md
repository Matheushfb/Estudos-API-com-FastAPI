# API com FastAPI - Estrutura e Boas Praticas

Este projeto usa uma estrutura base para APIs em `FastAPI`, focada em:

- organizacao por responsabilidade (rotas, schemas, servicos, configuracoes)
- seguranca por padrao
- boas praticas de Python (PEPs)
- principios do AWS Well-Architected Framework

## Alteracoes e criacoes recentes

Com base nos arquivos atuais do projeto, estas foram as mudancas observadas:

- **Corrigido import circular no modulo de autenticacao**:
  - erro identificado: `ImportError: cannot import name 'bcrypt_context' from partially initialized module 'app.main'`
  - causa raiz: `app/main.py` carregava `api_router` -> `auth.py` e `auth.py` importava `bcrypt_context` de `app.main`, gerando dependencia ciclica
  - acao aplicada: criado `app/core/security.py` para centralizar o `CryptContext`
  - ajuste de imports:
    - `app/api/v1/endpoints/auth.py` agora usa `from app.core.security import bcrypt_context`
    - `app/main.py` deixou de expor `bcrypt_context`
  - beneficio: desacoplamento entre bootstrap da API e regras de seguranca de senha, seguindo melhor separacao de responsabilidades
- **Criado endpoint `hello-world`**:
  - `app/api/v1/endpoints/hello.py` com `GET /hello-world`
  - `app/schemas/hello.py` com schema `HelloResponse`
  - `tests/test_hello.py` cobrindo retorno HTTP 200 e payload esperado
- **Alterado roteamento da API v1**:
  - `app/api/v1/router.py` passou a registrar `health_router` e `hello_router`
- **Alterado bootstrap da aplicacao**:
  - `app/main.py` configura metadados (`title`, `version`, docs) e inclui `api_router` com prefixo de versao
- **Mantido healthcheck operacional**:
  - `app/api/v1/endpoints/health.py` e `app/schemas/health.py` seguem expondo `GET /health`
  - `tests/test_health.py` valida status e resposta padrao
- **Dependencias atualizadas no ambiente do projeto**:
  - `requirements.txt` contem `fastapi`, `uvicorn[standard]`, `pydantic-settings`, `pytest` e `sqlalchemy`

### Endpoints disponiveis

- `GET /api/v1/health`
- `GET /api/v1/hello-world`

## Estrutura sugerida

```text
.
|-- app/
|   |-- api/
|   |   `-- v1/
|   |       |-- endpoints/
|   |       |   `-- health.py
|   |       `-- router.py
|   |-- core/
|   |   `-- config.py
|   |-- models/
|   |-- schemas/
|   |   `-- health.py
|   |-- services/
|   `-- main.py
|-- tests/
|   `-- test_health.py
|-- .env.example
|-- requirements.txt
`-- README.md
```

## Principios de estruturacao

- **`app/main.py`**: ponto de entrada da aplicacao; evita regra de negocio.
- **`app/api/v1/endpoints/`**: handlers HTTP por recurso (users, orders, etc.).
- **`app/schemas/`**: contratos de entrada e saida com Pydantic.
- **`app/services/`**: regras de negocio e orquestracao (sem acoplamento ao framework).
- **`app/models/`**: entidades de persistencia (ORM/SQLModel).
- **`app/core/`**: configuracoes, seguranca, logs, observabilidade.
- **`tests/`**: testes unitarios e de integracao por fluxo.

## Boas praticas FastAPI

- Versione rotas (`/api/v1`) para evolucao segura.
- Use `response_model` para contratos claros e validacao de saida.
- Defina dependencias via `Depends` para auth, DB session e controle de acesso.
- Separe validacao de dados (schemas) da regra de negocio (services).
- Use `APIRouter` modular por dominio.
- Configure docs e metadados da API com titulo, descricao e tags.

## Boas praticas de seguranca

- Nao comite segredos; use variaveis de ambiente e `.env.example`.
- Minimo privilegio em IAM, banco, filas e segredos.
- Use autenticacao forte (OAuth2/JWT), expiracao curta e rotacao de chaves.
- Valide e sanitize entradas; evite retornar detalhes internos em erros.
- Habilite TLS ponta a ponta e, em producao, use headers de seguranca.
- Adote rate limiting, auditoria, logs estruturados e monitoramento de anomalias.

## AWS Well-Architected aplicado

- **Security**: IAM least privilege, criptografia em transito e em repouso.
- **Reliability**: health checks, retries com backoff e timeouts.
- **Performance Efficiency**: async quando necessario e caches com criterio.
- **Cost Optimization**: autoscaling, right-sizing e observabilidade de custo.
- **Operational Excellence**: CI/CD, testes automatizados, logs e runbooks.
- **Sustainability**: evite overprovisioning e optimize uso de recursos.

## PEPs relevantes

- PEP 8: estilo de codigo consistente.
- PEP 257: docstrings objetivas.
- PEP 484: type hints para manutencao e qualidade.
- PEP 20: "Simple is better than complex".

## Como executar

1. Crie e ative um ambiente virtual.
2. Instale dependencias:

```bash
pip install -r requirements.txt
```

3. Copie variaveis de ambiente:

```bash
cp .env.example .env
```

4. Rode a API:

```bash
uvicorn app.main:app --reload
```

5. Acesse:
- Swagger: `http://127.0.0.1:8000/docs`
- Healthcheck: `http://127.0.0.1:8000/api/v1/health`

## Evolucao recomendada

- Adicionar autenticao/autorizacao por escopo.
- Incluir camada de repositorio para persistencia.
- Configurar migrations (Alembic).
- Implementar logs estruturados e tracing distribuido.
- Adicionar pipeline CI com lint, test e scan de seguranca.

## Como criar uma nova rota (exemplo: hello-world)

Siga sempre este fluxo para manter a API organizada:

1. Crie o schema de resposta em `app/schemas/`.
2. Crie o endpoint em `app/api/v1/endpoints/`.
3. Registre o router no arquivo `app/api/v1/router.py`.
4. Crie um teste em `tests/`.

### 1) Schema

Arquivo `app/schemas/hello.py`:

```python
from pydantic import BaseModel


class HelloResponse(BaseModel):
    message: str
```

### 2) Endpoint

Arquivo `app/api/v1/endpoints/hello.py`:

```python
from fastapi import APIRouter

from app.schemas.hello import HelloResponse

router = APIRouter()


@router.get("/hello-world", response_model=HelloResponse, summary="Mensagem Hello World")
async def hello_world() -> HelloResponse:
    return HelloResponse(message="Hello World")
```

### 3) Registro do router

No `app/api/v1/router.py`, inclua o novo router:

```python
from app.api.v1.endpoints.hello import router as hello_router

api_router.include_router(hello_router, tags=["hello"])
```

### 4) Teste

Arquivo `tests/test_hello.py`:

```python
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_hello_world_returns_message() -> None:
    response = client.get("/api/v1/hello-world")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}
```

### Validar

- Endpoint: `GET /api/v1/hello-world`
- Swagger: `http://127.0.0.1:8000/docs`



Migração banco de dados:

Adicionar alembic ao requirements.txt
Rodar comando alembic init alembic

Alterar a linha sqlalchemy.url com a URL do seu banco.

Para importar o Base do models primeiro importr o sys e os dentro do env.py e em seguida adicione essa linha ao seu /alembic/env.py -> sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))) 

Ficará da seguinte forma:

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


Para iniciar a migração rode 
alembic revision --autogenerate -m "Mensagem"

em seguida para criar o banco de fato:
alembic upgrade head

Este mesmo comando rodamos caso venhamos a adicionar ou remover alguma coluna, MUITO CUIDADO!

