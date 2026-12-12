import { useState, useEffect } from "react";
import axios from "axios";
import "./App.css";

const API_BASE = import.meta.env.VITE_API_BASE || "http://localhost:8000";

const STATUS_COLORS = {
  pending: "#fff3e0",
  complete: "#e8f5e9",
  doing: "#e3f2fd",
};

const STATUS_LABELS = {
  pending: "Pending",
  complete: "Complete",
  doing: "Doing",
};

function App() {
  const [tasks, setTasks] = useState([]);
  const [input, setInput] = useState("");
  const [editingId, setEditingId] = useState(null);
  const [editInput, setEditInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const fetchTasks = async () => {
    try {
      setLoading(true);
      const { data } = await axios.get(`${API_BASE}/tasks`);
      setTasks(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchTasks();
  }, []);

  const addTask = async () => {
    const text = input.trim();
    if (!text) return;

    try {
      setLoading(true);
      setError(null);

      const { data } = await axios.post(`${API_BASE}/tasks`, {
        text,
        status: "pending",
      });

      setTasks((prev) => [...prev, data]);
      setInput("");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const deleteTask = async (id) => {
    try {
      await axios.delete(`${API_BASE}/tasks/${id}`);
      setTasks((prev) => prev.filter((t) => t.id !== id));
    } catch (err) {
      setError(err.message);
    }
  };

  const updateTask = async (id, changes) => {
    const current = tasks.find((task) => task.id === id);
    if (!current) return;

    const { data } = await axios.put(`${API_BASE}/tasks/${id}`, {
      ...current,
      ...changes,
    });

    setTasks((prev) => prev.map((task) => (task.id === id ? data : task)));
    return data;
  };

  const setStatus = async (id, status) => {
    try {
      await updateTask(id, { status });
    } catch (err) {
      setError(err.message);
    }
  };

  const toggleComplete = async (id) => {
    const task = tasks.find((t) => t.id === id);
    await setStatus(id, task.status === "complete" ? "pending" : "complete");
  };

  const toggleDoing = async (id) => {
    const task = tasks.find((t) => t.id === id);
    await setStatus(id, task.status === "doing" ? "pending" : "doing");
  };

  const startEdit = (task) => {
    setEditingId(task.id);
    setEditInput(task.text);
  };

  const saveEdit = async (id) => {
    const text = editInput.trim();
    if (!text) return;

    try {
      await updateTask(id, { text });
      setEditingId(null);
      setEditInput("");
    } catch (err) {
      setError(err.message);
    }
  };

  const cancelEdit = () => {
    setEditingId(null);
    setEditInput("");
  };

  return (
    <div className="app">
      <div className="container">
        <h1>Task Manager</h1>
        {error && <div className="error">{error}</div>}
        <div className="input-group">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && addTask()}
            placeholder="Add a new task..."
            disabled={loading}
          />
          <button onClick={addTask} disabled={loading || !input.trim()}>
            {loading ? "Adding..." : "Add"}
          </button>
        </div>
        <ul className="task-list">
          {tasks.length === 0 ? (
            <li className="empty">No tasks yet. Add one above!</li>
          ) : (
            tasks.map((task) => (
              <li
                key={task.id}
                className="task-item-row"
                style={{
                  backgroundColor: STATUS_COLORS[task.status] || "#fff",
                }}
              >
                {editingId === task.id ? (
                  <div className="edit-form">
                    <input
                      type="text"
                      value={editInput}
                      onChange={(e) => setEditInput(e.target.value)}
                      onKeyDown={(e) => e.key === "Enter" && saveEdit(task.id)}
                      autoFocus
                    />
                    <button onClick={() => saveEdit(task.id)}>Save</button>
                    <button onClick={cancelEdit}>Cancel</button>
                  </div>
                ) : (
                  <>
                    <div className="task-info">
                      <input
                        type="checkbox"
                        checked={task.status === "complete"}
                        onChange={() => toggleComplete(task.id)}
                      />
                      <span className="status-badge">
                        {STATUS_LABELS[task.status]}
                      </span>
                      <span className="task-text">{task.text}</span>
                    </div>
                    <div className="task-actions">
                      <button
                        onClick={() => toggleDoing(task.id)}
                        className={`status-btn ${task.status === "doing" ? "active" : ""}`}
                      >
                        Doing
                      </button>
                      <button onClick={() => startEdit(task)}>Edit</button>
                      <button onClick={() => deleteTask(task.id)}>
                        Delete
                      </button>
                    </div>
                  </>
                )}
              </li>
            ))
          )}
        </ul>
        <div className="stats">
          <span>Total: {tasks.length}</span>
          <span>
            Pending: {tasks.filter((t) => t.status === "pending").length}
          </span>
          <span>Doing: {tasks.filter((t) => t.status === "doing").length}</span>
          <span>
            Complete: {tasks.filter((t) => t.status === "complete").length}
          </span>
        </div>
      </div>
    </div>
  );
}

export default App;
