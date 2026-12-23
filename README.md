# Task Manager

Gerenciador de tarefas simples, criado como projeto de estudo de
**Spec-Driven Development (SDD)** — iniciado no [OpenCode](https://opencode.ai)
e adaptado para o **Google Antigravity**.

A ideia central: **a especificação é a fonte de verdade** — primeiro escrevemos
o contrato (`docs/spec.md` + `openapi.yaml`), e só depois implementamos o código
a partir dele.

## Stack

| Camada | Tecnologia |
|---|---|
| Backend | Python + FastAPI |
| Banco | PostgreSQL (SQLAlchemy + Alembic) |
| Frontend | React + Vite + TypeScript |
| Contrato | OpenAPI 3.0.3 (`openapi.yaml`) |
| Infra | Docker + Docker Compose |

## Estrutura

```
.
├── AGENTS.md           # Constituição e regras permanentes de SDD (Antigravity)
├── .agents/            # Config do fluxo SDD para Antigravity (agent + skill)
├── docs/spec.md        # Requisitos e critérios de aceite
├── openapi.yaml        # Contrato da API (fonte de verdade)
├── backend/            # API FastAPI
├── frontend/           # App React
└── docker-compose.yml  # Orquestração (api + frontend + db)
```

## Como rodar

```bash
docker compose up --build
```

- API: http://localhost:8000 (docs em `/docs`)
- Frontend: http://localhost:5173

## Fluxo SDD

1. **Especifique** — `docs/spec.md` + `openapi.yaml`
2. **Valide** — revise a spec antes de codar
3. **Implemente** — código a partir da spec
4. **Teste** — testes de contrato contra a spec
5. **Refine** — mudanças começam pela spec

Mais detalhes em `AGENTS.md` e na skill `.agents/skills/sdd/SKILL.md`.
