import { useEffect, useState } from 'react'
import * as api from '../api/todos'
import TodoForm from './TodoForm'
import TodoList from './TodoList'

export default function TodoPage({ email, onLogout }) {
  const [todos, setTodos] = useState([])
  const [status, setStatus] = useState('loading') // loading, ready, or failed
  const [error, setError] = useState('')

  function loadTodos() {
    api
      .getTodos()
      .then((data) => {
        setTodos(data)
        setStatus('ready')
      })
      .catch((err) => {
        setError(err.message)
        setStatus('failed')
      })
  }

  // The empty array means: run this once, when the page first opens.
  useEffect(() => {
    loadTodos()
  }, [])

  function handleRetry() {
    setError('')
    setStatus('loading')
    loadTodos()
  }

  // Runs an API call and returns true if it worked, false if it failed.
  async function run(action) {
    setError('')
    try {
      await action()
      return true
    } catch (err) {
      setError(err.message)
      return false
    }
  }

  function handleAdd(todo) {
    return run(async () => {
      const created = await api.createTodo(todo)
      setTodos((current) => [created, ...current])
    })
  }

  function handleUpdate(id, changes) {
    return run(async () => {
      const updated = await api.updateTodo(id, changes)
      setTodos((current) =>
        current.map((todo) => (todo.id === id ? updated : todo)),
      )
    })
  }

  function handleDelete(id) {
    return run(async () => {
      await api.deleteTodo(id)
      setTodos((current) => current.filter((todo) => todo.id !== id))
    })
  }

  const remaining = todos.filter((todo) => !todo.is_completed).length

  return (
    <main className="app">
      <div className="account">
        <span>{email}</span>
        <button type="button" onClick={onLogout}>
          Log out
        </button>
      </div>

      <header className="app-header">
        <h1>Todos</h1>
        {status === 'ready' && todos.length > 0 && (
          <p>
            {remaining} of {todos.length} left to do
          </p>
        )}
      </header>

      {error && (
        <p className="error" role="alert">
          {error}
        </p>
      )}

      {status === 'loading' && <p className="message">Loading todos...</p>}

      {status === 'failed' && (
        <button type="button" onClick={handleRetry}>
          Try again
        </button>
      )}

      {status === 'ready' && (
        <>
          <TodoForm onAdd={handleAdd} />
          <TodoList
            todos={todos}
            onUpdate={handleUpdate}
            onDelete={handleDelete}
          />
        </>
      )}
    </main>
  )
}
