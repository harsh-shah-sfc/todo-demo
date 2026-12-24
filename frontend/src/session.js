// Keeps the login in localStorage so it survives a page refresh.
const KEY = 'todo-session'

export function loadSession() {
  try {
    const session = JSON.parse(localStorage.getItem(KEY))
    return session?.token && session?.email ? session : null
  } catch {
    return null
  }
}

export function saveSession(session) {
  localStorage.setItem(KEY, JSON.stringify(session))
}

export function clearSession() {
  localStorage.removeItem(KEY)
}
