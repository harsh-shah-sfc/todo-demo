import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    // Allow access through the ngrok tunnel.
    allowedHosts: ['tackle-protozoan-paver.ngrok-free.dev'],
    // During development, send every /api request to the FastAPI backend.
    proxy: {
      '/api': 'http://127.0.0.1:8000',
    },
  },
})
