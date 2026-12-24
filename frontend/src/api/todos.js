import { request, sendJson } from './client'

// The slash at the end matters: the FastAPI routes are defined with it.
const BASE_URL = '/api/v1/todos/'

export function getTodos() {
  return request(BASE_URL)
}

export function createTodo(todo) {
  return sendJson(BASE_URL, 'POST', todo)
}

export function updateTodo(id, changes) {
  return sendJson(`${BASE_URL}${id}`, 'PATCH', changes)
}

export function deleteTodo(id) {
  return request(`${BASE_URL}${id}`, { method: 'DELETE' })
}
