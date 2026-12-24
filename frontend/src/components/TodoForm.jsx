import { useState } from 'react'

export default function TodoForm({ onAdd }) {
  const [title, setTitle] = useState('')
  const [description, setDescription] = useState('')
  const [saving, setSaving] = useState(false)

  async function handleSubmit(event) {
    event.preventDefault() // stop the browser from reloading the page
    setSaving(true)

    const added = await onAdd({
      title: title.trim(),
      description: description.trim() || null,
    })

    // Keep the typed text if saving failed, so nothing is lost.
    if (added) {
      setTitle('')
      setDescription('')
    }
    setSaving(false)
  }

  return (
    <form className="card todo-form" onSubmit={handleSubmit}>
      <label>
        Title
        <input
          value={title}
          onChange={(event) => setTitle(event.target.value)}
          maxLength={200}
          disabled={saving}
          required
        />
      </label>
      <label>
        Description (optional)
        <textarea
          value={description}
          onChange={(event) => setDescription(event.target.value)}
          rows={2}
          disabled={saving}
        />
      </label>
      <button className="primary" disabled={saving || !title.trim()}>
        {saving ? 'Adding...' : 'Add todo'}
      </button>
    </form>
  )
}
