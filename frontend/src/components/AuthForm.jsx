import { useState } from 'react'
import * as api from '../api/auth'

export default function AuthForm({ notice, onAuthenticated }) {
  const [mode, setMode] = useState('login') // login or signup
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)

  const isSignup = mode === 'signup'

  async function handleSubmit(event) {
    event.preventDefault()
    setError('')
    setBusy(true)
    try {
      const send = isSignup ? api.signup : api.login
      onAuthenticated(await send(email.trim(), password))
    } catch (err) {
      setError(err.message)
      setBusy(false)
    }
  }

  function switchMode() {
    setMode(isSignup ? 'login' : 'signup')
    setPassword('')
    setError('')
  }

  return (
    <main className="app auth">
      <h1>{isSignup ? 'Create an account' : 'Log in'}</h1>

      {notice && !error && <p className="message">{notice}</p>}
      {error && (
        <p className="error" role="alert">
          {error}
        </p>
      )}

      <form className="card todo-form" onSubmit={handleSubmit}>
        <label>
          Email
          <input
            type="email"
            autoComplete="email"
            value={email}
            onChange={(event) => setEmail(event.target.value)}
            disabled={busy}
            required
          />
        </label>
        <label>
          {isSignup ? 'Password (at least 8 characters)' : 'Password'}
          <input
            type="password"
            autoComplete={isSignup ? 'new-password' : 'current-password'}
            value={password}
            onChange={(event) => setPassword(event.target.value)}
            minLength={isSignup ? 8 : undefined}
            maxLength={128}
            disabled={busy}
            required
          />
        </label>
        <button className="primary" disabled={busy}>
          {busy ? 'Please wait...' : isSignup ? 'Sign up' : 'Log in'}
        </button>
      </form>

      <p className="message">
        {isSignup ? 'Already have an account?' : 'New here?'}{' '}
        <button
          type="button"
          className="link"
          onClick={switchMode}
          disabled={busy}
        >
          {isSignup ? 'Log in' : 'Create an account'}
        </button>
      </p>
    </main>
  )
}
