import { sendJson } from './client'

export function signup(email, password) {
  return sendJson('/api/v1/auth/signup', 'POST', { email, password })
}

export function login(email, password) {
  return sendJson('/api/v1/auth/login', 'POST', { email, password })
}
