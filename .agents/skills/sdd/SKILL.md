---
name: sdd
description: >-
  Use esta skill quando o usuário pedir para criar ou revisar uma especificação,
  iniciar uma nova iteração/feature seguindo Spec-Driven Development (SDD), ou
  implementar e validar código a partir de docs/spec.md e openapi.yaml.
---

# Spec-Driven Development (SDD) — Task Manager

Este projeto segue **Spec-Driven Development**: a especificação é a fonte de
verdade, e backend, banco, frontend e testes derivam dela.

## Artefatos da spec (fonte de verdade)

- `docs/spec.md` — requisitos funcionais (`RF-*`), critérios de aceite (`CA-*`) e escopo.
- `openapi.yaml` — contrato da API (OpenAPI 3.0.3).

## Ciclo obrigatório (sempre nesta ordem)

### 1. Especifique
- Se a ideia tiver ambiguidades ou decisões de design em aberto, esclareça primeiro com o usuário (o usuário pode usar `/grill-me`).
- Delegue a escrita/atualização de `docs/spec.md` e `openapi.yaml` ao subagent `spec-writer`.
- O `spec-writer` edita **apenas** artefatos de spec (`docs/**`, `openapi.yaml`), nunca código de implementação.

### 2. Valide (Human Gate)
- Apresente o resumo das mudanças em `docs/spec.md` e `openapi.yaml` e os pontos que precisam de decisão.
- **Pare e aguarde aprovação explícita do usuário** antes de planejar ou editar qualquer código.
- Para mudanças maiores, recomende ou execute o planejamento técnico (`/plan`) cobrindo migrations, rotas, schemas e UI antes da implementação.

### 3. Implemente (a partir da spec aprovada)
Siga esta ordem para manter o contrato sincronizado de ponta a ponta:
1. **Banco de dados:** atualize `backend/app/models.py` e crie a migration Alembic em `backend/alembic/versions/` se houver mudança de schema.
2. **Backend:** atualize `backend/app/schemas.py` e `backend/app/routers/` respeitando exatamente os paths, status codes, schemas e `operationId`s de `openapi.yaml`.
3. **Contrato no Frontend:** rode `npm run generate:api` em `frontend/` para regenerar `frontend/src/api/schema.d.ts` a partir de `openapi.yaml`.
4. **UI:** atualize os componentes em `frontend/src/` usando os tipos gerados em `src/api/schema.d.ts`.

### 4. Teste e verifique contra a spec
1. Atualize/adicione testes em `backend/tests/test_contract.py` e `backend/tests/test_tasks.py` mapeados aos `RF-*` / `CA-*` de `docs/spec.md`.
2. Execute:
   - `cd backend && .venv/bin/pytest`
   - `cd frontend && npm run lint && npm run build`
3. Confira cada critério de aceite (`CA-*`) em `docs/spec.md` e reporte explicitamente o status de cada um.

### 5. Refine
- Qualquer mudança de requisito, ajuste de payload ou nova iteração (ex.: paginação, ordenação, categorias, autenticação) recomeça obrigatoriamente no **passo 1**.

## Regras de disciplina

- NUNCA implemente código antes de a spec estar escrita e validada.
- Se precisar mudar um endpoint ou schema durante a implementação, pare, atualize `openapi.yaml` e `docs/spec.md` primeiro e valide a mudança.
- Nunca edite `frontend/src/api/schema.d.ts` manualmente; sempre gere a partir de `openapi.yaml`.
- Idioma dos artefatos: português (`pt-BR`).
