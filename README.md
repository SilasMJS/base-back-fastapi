# Base de back-end: FastAPI

Ponto de partida para APIs em **Python + FastAPI**. Só a estrutura: pastas organizadas, configuração, banco, migrações, testes e Docker. Não tem login nem recursos prontos. Você começa daqui e adiciona o que o projeto precisa.

## Como usar

1. Clique em **Use this template** no GitHub (ou copie a pasta).
2. Troque o nome do projeto (`APP_NOME` no `.env`, título no README).
3. Rode e comece a criar.

## O que já vem

- FastAPI com CORS configurável
- Configurações por `.env`
- SQLAlchemy 2 e Alembic (migrações) prontos para o primeiro modelo
- Rota de saúde (`GET /saude`) e teste de exemplo
- Docker Compose com PostgreSQL
- pytest e Ruff

## Organização das pastas

```
base-back-fastapi/
├── app/
│   ├── main.py              # cria o app, CORS e registra as rotas
│   ├── core/
│   │   └── config.py        # configurações (lidas do .env)
│   ├── db/
│   │   ├── base_class.py    # classe Base dos modelos
│   │   ├── base.py          # reúne Base + modelos (usado pelo Alembic)
│   │   └── session.py       # engine, sessão e get_db
│   ├── models/              # tabelas (SQLAlchemy)
│   ├── schemas/             # entrada e saída da API (Pydantic)
│   ├── services/            # regras de negócio e acesso ao banco
│   └── api/
│       ├── deps.py          # dependências (sessão do banco etc.)
│       └── rotas/           # um arquivo por recurso (hoje só saude.py)
├── migrations/              # migrações do Alembic
├── tests/                   # testes automatizados
├── Dockerfile
├── docker-compose.yml       # API + PostgreSQL
├── requirements.txt
└── .env.example
```

Responsabilidades: **rotas** só recebem e respondem, **services** têm a lógica, **models** descrevem o banco e **schemas** descrevem o que entra e sai.

## Como rodar

### Com Docker (API + PostgreSQL)

```powershell
docker compose up --build
```

API em http://localhost:8000 e documentação em http://localhost:8000/docs.

### Sem Docker (SQLite)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

### Testes e lint

```powershell
pytest
ruff check .
```

## Como criar um recurso novo

1. Crie o modelo em `app/models/` e importe-o em `app/db/base.py`.
2. Crie os schemas em `app/schemas/`.
3. Escreva a lógica em `app/services/`.
4. Crie as rotas em `app/api/rotas/` e registre em `app/main.py`.
5. Gere e aplique a migração:
   ```powershell
   alembic revision --autogenerate -m "descreva a mudança"
   alembic upgrade head
   ```
6. Escreva os testes em `tests/`.

## Ainda não incluído

Autenticação (login e JWT), recursos de exemplo e CI. Adicione conforme o projeto pedir.
