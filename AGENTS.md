# AGENTS.md — Task Manager (Spec-Driven Development)

Este repositório é um projeto de estudo de **Spec-Driven Development (SDD)**.
A especificação é sempre a fonte de verdade — o código deriva dela, nunca o contrário.

## Fonte de verdade (artefatos de spec)

- `docs/spec.md` — visão geral, entidades, requisitos funcionais (`RF-*`), critérios de aceite (`CA-*`) e requisitos não funcionais (`RNF-*`).
- `openapi.yaml` — contrato OpenAPI 3.0.3 da API (schemas, endpoints, `operationId`s e respostas).

## Stack do projeto

- **Backend:** Python + FastAPI + SQLAlchemy + Alembic + PostgreSQL (`backend/`)
- **Frontend:** React + Vite + TypeScript + `openapi-fetch` + `openapi-typescript` (`frontend/`)
- **Infra:** Docker + Docker Compose (`docker-compose.yml`)

## Regras de disciplina SDD

1. **Spec antes do código:** NUNCA implemente código (backend, migrations ou frontend) antes de `docs/spec.md` e `openapi.yaml` estarem atualizados e validados pelo usuário.
2. **Contrato primeiro:** qualquer criação ou alteração de endpoint, parâmetro ou schema começa em `openapi.yaml`.
3. **Subagent de spec:** para redigir ou revisar especificações, delegue ao subagent `spec-writer` (`.agents/agents/spec-writer.md`), que edita apenas artefatos de spec e nunca toca em código.
4. **Tipos sincronizados no frontend:** após qualquer mudança em `openapi.yaml`, regenere `frontend/src/api/schema.d.ts` com `npm run generate:api` em `frontend/`. Nunca edite `schema.d.ts` manualmente.
5. **Cobertura de contrato e aceite:** toda alteração deve manter os testes de contrato (`backend/tests/test_contract.py`) verdes e cobrir os critérios de aceite (`CA-*`) em `backend/tests/`.
6. **Idioma:** artefatos de spec, mensagens de erro da API, UI e documentação em português (`pt-BR`).

## Comandos de verificação

- **Testes do backend (contrato + critérios de aceite):**
  ```bash
  cd backend && .venv/bin/pytest
  ```
- **Regenerar tipos TypeScript a partir de `openapi.yaml`:**
  ```bash
  cd frontend && npm run generate:api
  ```
- **Lint e build do frontend:**
  ```bash
  cd frontend && npm run lint && npm run build
  ```
- **Subir stack completa:**
  ```bash
  docker compose up --build
  ```

## Fluxo detalhado

Consulte a skill `sdd` em `.agents/skills/sdd/SKILL.md` ao iniciar qualquer nova feature ou iteração.
