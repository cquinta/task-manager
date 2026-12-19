import { useEffect, useState, type FormEvent } from 'react'
import { api } from './api/client'
import type { components } from './api/schema'
import './App.css'

type Task = components['schemas']['Task']
type TaskStatus = components['schemas']['TaskStatus']

const STATUS_LABELS: Record<TaskStatus, string> = {
  todo: 'A fazer',
  in_progress: 'Em andamento',
  done: 'Concluída',
}

const NEXT_STATUS: Record<TaskStatus, TaskStatus> = {
  todo: 'in_progress',
  in_progress: 'done',
  done: 'todo',
}

export default function App() {
  const [tasks, setTasks] = useState<Task[]>([])
  const [filter, setFilter] = useState<'' | TaskStatus>('')
  const [title, setTitle] = useState('')
  const [error, setError] = useState<string | null>(null)

  async function load() {
    const { data, error } = await api.GET('/tasks', {
      params: { query: filter ? { status: filter } : {} },
    })
    if (data) setTasks(data)
    else if (error) setError('Não foi possível carregar as tarefas.')
  }

  async function handleCreate(e: FormEvent<HTMLFormElement>) {
    e.preventDefault()
    if (!title.trim()) return
    const { error } = await api.POST('/tasks', { body: { title: title.trim() } })
    if (error) setError('Não foi possível criar a tarefa.')
    else {
      setTitle('')
      await load()
    }
  }

  async function advance(task: Task) {
    const { error } = await api.PUT('/tasks/{task_id}', {
      params: { path: { task_id: task.id } },
      body: { status: NEXT_STATUS[task.status] },
    })
    if (error) setError('Não foi possível atualizar a tarefa.')
    else await load()
  }

  async function remove(task: Task) {
    const { error } = await api.DELETE('/tasks/{task_id}', {
      params: { path: { task_id: task.id } },
    })
    if (error) setError('Não foi possível remover a tarefa.')
    else await load()
  }

  useEffect(() => {
    load()
  }, [filter])

  return (
    <div className="app">
      <h1>Task Manager</h1>

      <form className="new-task" onSubmit={handleCreate}>
        <input
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="Nova tarefa..."
          maxLength={200}
        />
        <button type="submit">Adicionar</button>
      </form>

      <div className="filters">
        <label>
          Filtro:
          <select
            value={filter}
            onChange={(e) => setFilter(e.target.value as TaskStatus | '')}
          >
            <option value="">Todas</option>
            <option value="todo">A fazer</option>
            <option value="in_progress">Em andamento</option>
            <option value="done">Concluída</option>
          </select>
        </label>
      </div>

      {error && <p className="error">{error}</p>}

      <ul className="tasks">
        {tasks.length === 0 && <li className="empty">Nenhuma tarefa.</li>}
        {tasks.map((task) => (
          <li key={task.id} className={`task task--${task.status}`}>
            <div className="task-info">
              <span className="task-title">{task.title}</span>
              {task.description && (
                <span className="task-desc">{task.description}</span>
              )}
            </div>
            <span className="badge">{STATUS_LABELS[task.status]}</span>
            <button onClick={() => advance(task)}>
              → {STATUS_LABELS[NEXT_STATUS[task.status]]}
            </button>
            <button className="danger" onClick={() => remove(task)}>
              Remover
            </button>
          </li>
        ))}
      </ul>
    </div>
  )
}
