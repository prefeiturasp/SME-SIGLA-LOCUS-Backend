# SME-SIGLA-LOCUS-Backend

Microsserviço **Locus** do SIGLA.

## Setup local

```bash
python3.12 -m venv .venv
source .venv/bin/activate
make install
cp .env.example .env
make migrate
make runserver
```

## Health check

```bash
curl http://localhost:8000/health
# {"status":"ok"}
```

## Estrutura

```text
locus-backend/
├── apps/
│   └── core/          # App base (BaseModel + /health)
├── config/            # Settings, urls, wsgi
├── requirements/      # Dependências por ambiente
├── manage.py
├── Dockerfile
├── docker-compose.yml
└── Makefile
```
