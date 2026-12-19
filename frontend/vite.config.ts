import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    // Em desenvolvimento, encaminha as chamadas da API para o backend local.
    proxy: {
      '/tasks': 'http://localhost:8000',
      '/health': 'http://localhost:8000',
    },
  },
})
