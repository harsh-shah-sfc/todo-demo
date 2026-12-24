// Shared code for every API call: adds the login token and handles errors.

let token = null
let onSessionExpired = () => {}

export function setToken(newToken) {
  token = newToken
}

// App.jsx passes in a function to run when the backend rejects our token.
export function setSessionExpiredHandler(handler) {
  onSessionExpired = handler
}

function getErrorMessage(body) {
  // FastAPI sends a string for most errors and a list for validation errors.
  if (typeof body?.detail === 'string') return body.detail
  if (Array.isArray(body?.detail)) {
    return body.detail.map((item) => item.msg).join(', ')
  }
  return 'The server could not be reached or returned an error. Is the backend running?'
}

export async function request(url, options = {}) {
  const sentToken = token
  const headers = { ...options.headers }
  if (sentToken) headers.Authorization = `Bearer ${sentToken}`

  let response
  try {
    response = await fetch(url, { ...options, headers })
  } catch {
    throw new Error('Cannot reach the server. Check your connection and try again.')
  }

  // fetch does not throw for 4xx and 5xx responses, so check for them here.
  if (!response.ok) {
    // 401 means the token is invalid or too old. Ignore replies to an old token.
    if (response.status === 401 && sentToken && sentToken === token) {
      onSessionExpired()
    }
    const body = await response.json().catch(() => null)
    throw new Error(getErrorMessage(body))
  }

  // 204 No Content (delete) has no body to read.
  if (response.status === 204) return null

  return response.json()
}

export function sendJson(url, method, data) {
  return request(url, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  })
}
