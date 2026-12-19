import createClient from 'openapi-fetch'
import type { paths } from './schema'

// Cliente tipado gerado a partir do contrato (openapi.yaml).
// Usa URL relativa: em dev o Vite faz proxy; em produção o nginx faz proxy.
export const api = createClient<paths>({ baseUrl: '' })
