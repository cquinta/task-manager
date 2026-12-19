# Especificação — Task Manager

> **Status:** em revisão — não implementar até aprovação.
> **Stack:** FastAPI (Python) · PostgreSQL · React + Vite + TS · Docker

## 1. Visão geral

Um gerenciador de tarefas simples (CRUD) para demonstrar o fluxo de
Spec-Driven Development de ponta a ponta: spec → API → banco → frontend → containers.

## 2. Entidades

### Tarefa (Task)

| Campo | Tipo | Regras |
|---|---|---|
| `id` | UUID | gerado pelo servidor |
| `title` | string | obrigatório, 1–200 caracteres |
| `description` | string | opcional, até 2000 caracteres |
| `status` | enum | `todo` \| `in_progress` \| `done` (padrão `todo`) |
| `created_at` | datetime | gerado pelo servidor |
| `updated_at` | datetime | atualizado a cada mudança |

## 3. Requisitos funcionais

Cada requisito possui critérios de aceite verificáveis.

### RF-01 — Criar tarefa (`POST /tasks`)
- **CA-01.1:** aceita `title` obrigatório e `description`/`status` opcionais.
- **CA-01.2:** retorna `201` com a tarefa criada (`id` e timestamps preenchidos).
- **CA-01.3:** `title` vazio → `422` com mensagem de erro.

### RF-02 — Listar tarefas (`GET /tasks`)
- **CA-02.1:** retorna `200` com a lista (vazia se não houver tarefas).
- **CA-02.2:** aceita filtro `?status=` para filtrar por estado.

### RF-03 — Buscar tarefa (`GET /tasks/{id}`)
- **CA-03.1:** `id` existente → `200` com a tarefa.
- **CA-03.2:** `id` inexistente → `404`.

### RF-04 — Atualizar tarefa (`PUT /tasks/{id}`)
- **CA-04.1:** atualiza os campos enviados; `updated_at` muda.
- **CA-04.2:** `id` inexistente → `404`.
- **CA-04.3:** campos inválidos → `422`.

### RF-05 — Remover tarefa (`DELETE /tasks/{id}`)
- **CA-05.1:** `id` existente → `204`.
- **CA-05.2:** `id` inexistente → `404`.

### RF-06 — Health check (`GET /health`)
- **CA-06.1:** retorna `200` com `{ "status": "ok" }`.

## 4. Requisitos não funcionais

- **RNF-01:** API documentada e validada pelo contrato `openapi.yaml`.
- **RNF-02:** persistência em PostgreSQL, com migrations (Alembic).
- **RNF-03:** app completo sobe com `docker compose up` (api + frontend + db).
- **RNF-04:** testes de contrato garantem aderência à spec.

## 5. Fora de escopo (futuras iterações)

- Autenticação e usuários
- Ordenação e paginação
- Categorias/etiquetas

Estes itens serão adicionados **mudando a spec primeiro** (exercício da fase 8).
