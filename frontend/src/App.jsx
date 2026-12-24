import { useEffect, useState } from 'react'
import { setSessionExpiredHandler, setToken } from './api/client'
import AuthForm from './components/AuthForm'
import TodoPage from './components/TodoPage'
import { clearSession, loadSession, saveSession } from './session'

// Restore a saved login before the first render, so the first request has the token.
const savedSession = loadSession()
setToken(savedSession?.token ?? null)

export default function App() {
  const [session, setSession] = useState(savedSession)
  const [notice, setNotice] = useState('')

  function endSession(message) {
    setToken(null)
    clearSession()
    setSession(null)
    setNotice(message)
  }

  useEffect(() => {
    setSessionExpiredHandler(() =>
      endSession('Your session has expired. Please log in again.'),
    )
  }, [])

  function handleAuthenticated(result) {
    const newSession = { token: result.access_token, email: result.user.email }
    setToken(newSession.token)
    saveSession(newSession)
    setNotice('')
    setSession(newSession)
  }

  if (!session) {
    return <AuthForm notice={notice} onAuthenticated={handleAuthenticated} />
  }

  return <TodoPage email={session.email} onLogout={() => endSession('')} />
}
