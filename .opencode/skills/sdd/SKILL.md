---
name: Spec-Driven Development
description: Fluxo de trabalho SDD deste projeto — escrever e validar a spec antes de implementar código.
---

# Spec-Driven Development (SDD)

Este projeto segue **Spec-Driven Development**: a especificação é a fonte de
verdade, e o código é implementado a partir dela.

## Artefatos da spec (fonte de verdade)

- `docs/spec.md` — requisitos e critérios de aceite
- `openapi.yaml` — contrato da API (OpenAPI 3.0.3)

## Ciclo (sempre nesta ordem)

1. **Especifique** — escreva/atualize `docs/spec.md` e `openapi.yaml`.
2. **Valide** — confirme com o usuário que a spec está correta e completa.
3. **Implemente** — código (backend, banco, frontend) a partir da spec.
4. **Teste** — testes de contrato que validam o código contra a spec.
5. **Refine** — qualquer mudança de feature começa de novo no passo 1.

## Regras de disciplina

- NUNCA implemente código antes de a spec estar escrita e validada.
- Se mudar um endpoint ou schema, mude PRIMEIRO `openapi.yaml`, depois o código.
- `openapi.yaml` é o contrato: código e testes derivam dele.
- Idioma dos artefatos: português (pt-BR).

## Como usar o agent `spec-writer`

Para escrever ou revisar a spec de uma feature, dispare o subagent `spec-writer`.
Ele edita apenas os artefatos da spec (`docs/**`, `*.yaml`), nunca o código.
