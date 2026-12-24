import { useState } from 'react'

export default function TodoItem({ todo, onUpdate, onDelete }) {
  const [editing, setEditing] = useState(false)
  const [title, setTitle] = useState('')
  const [description, setDescription] = useState('')
  const [busy, setBusy] = useState(false)

  function startEditing() {
    setTitle(todo.title)
    setDescription(todo.description ?? '')
    setEditing(true)
  }

  async function handleToggle() {
    setBusy(true)
    await onUpdate(todo.id, { is_completed: !todo.is_completed })
    setBusy(false)
  }

  async function handleSave(event) {
    event.preventDefault()
    setBusy(true)
    const saved = await onUpdate(todo.id, {
      title: title.trim(),
      description: description.trim() || null,
    })
    setBusy(false)
    if (saved) setEditing(false)
  }

  async function handleDelete() {
    setBusy(true)
    const deleted = await onDelete(todo.id)
    // After a successful delete this item is gone, so only reset on failure.
    if (!deleted) setBusy(false)
  }

  if (editing) {
    return (
      <li className="card">
        <form className="todo-form" onSubmit={handleSave}>
          <label>
            Title
            <input
              value={title}
              onChange={(event) => setTitle(event.target.value)}
              maxLength={200}
              disabled={busy}
              required
              autoFocus
            />
          </label>
          <label>
            Description (optional)
            <textarea
              value={description}
              onChange={(event) => setDescription(event.target.value)}
              rows={2}
              disabled={busy}
            />
          </label>
          <div className="actions">
            <button className="primary" disabled={busy || !title.trim()}>
              {busy ? 'Saving...' : 'Save'}
            </button>
            <button
              type="button"
              onClick={() => setEditing(false)}
              disabled={busy}
            >
              Cancel
            </button>
          </div>
        </form>
      </li>
    )
  }

  return (
    <li className={todo.is_completed ? 'card todo done' : 'card todo'}>
      <label className="todo-main">
        <input
          type="checkbox"
          checked={todo.is_completed}
          onChange={handleToggle}
          disabled={busy}
        />
        <span className="todo-text">
          <span className="todo-title">{todo.title}</span>
          {todo.description && (
            <span className="todo-description">{todo.description}</span>
          )}
        </span>
      </label>
      <div className="actions">
        <button
          type="button"
          onClick={startEditing}
          disabled={busy}
          aria-label={`Edit ${todo.title}`}
        >
          Edit
        </button>
        <button
          type="button"
          className="danger"
          onClick={handleDelete}
          disabled={busy}
          aria-label={`Delete ${todo.title}`}
        >
          Delete
        </button>
      </div>
    </li>
  )
}
