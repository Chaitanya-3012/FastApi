# Task Manager

A full-stack task management application built with React and FastAPI.

The frontend provides task creation, editing, deletion, completion tracking, and an in-progress status. The backend exposes a REST API and currently stores tasks in memory.

## Features

- Create tasks
- Edit task text
- Delete tasks
- Mark tasks as complete or pending
- Mark tasks as doing or pending
- View total, pending, doing, and complete task counts
- Configure the backend URL through the frontend environment

## Tech Stack

### Frontend

- React 19
- Vite 8
- Axios
- JavaScript
- CSS
- Oxlint

### Backend

- FastAPI
- Pydantic
- SQLAlchemy
- python-dotenv
- PostgreSQL driver (`psycopg2`)
- Uvicorn
- Python 3.14+

## Repository Structure

```text
FastApi/
├── frontend/
│   ├── src/
│   │   ├── App.jsx       # Task UI and API calls
│   │   ├── App.css       # Component styles
│   │   ├── index.css     # Global styles
│   │   └── main.jsx      # React entry point
│   ├── package.json
│   └── vite.config.js
├── backend/
│   ├── src/backend/
│   │   ├── main.py       # FastAPI application and routes
│   │   ├── models.py     # Pydantic task model
│   │   ├── db.py         # SQLAlchemy engine configuration
│   │   └── db_model.py   # Reserved for the database model
│   └── pyproject.toml
└── README.md
```

## Prerequisites

- Node.js and npm
- Python 3.14 or newer
- [`uv`](https://docs.astral.sh/uv/) for backend dependency management

## Setup

### 1. Start the backend

```bash
cd backend
uv sync
uv run uvicorn backend.main:app --reload
```

The API will be available at <http://localhost:8000>. Interactive documentation is available at:

- Swagger UI: <http://localhost:8000/docs>
- ReDoc: <http://localhost:8000/redoc>

> **Database environment:** `backend/src/backend/db.py` loads `db_url` from an environment file. However, database persistence is not yet connected to the task routes. The API currently uses an in-memory task list.

### 2. Start the frontend

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Vite will print the local frontend URL, normally <http://localhost:5173>.

## Environment Variables

Create a `.env` file in the `backend` directory if you plan to use the database scaffolding:

```dotenv
db_url=postgresql://USER:PASSWORD@HOST:PORT/DATABASE
```

The shared `.gitignore` excludes `.env` and `.env.local`; never commit credentials.

The frontend can override the backend address:

```dotenv
VITE_API_BASE=http://localhost:8000
```

If it is not set, the frontend uses `http://localhost:8000`.

## API Endpoints

| Method | Route | Description |
| --- | --- | --- |
| `GET` | `/` | Returns a backend greeting |
| `GET` | `/tasks` | Lists all tasks |
| `POST` | `/tasks` | Creates a task |
| `PUT` | `/tasks/status/{id}?status=pending` | Updates a task status |
| `PUT` | `/tasks/edit/{id}` | Updates a task's text |
| `DELETE` | `/tasks/{id}` | Deletes a task |

### Task shape

```json
{
  "id": 1,
  "text": "Clean Room",
  "status": "pending"
}
```

Valid status values are:

- `pending`
- `doing`
- `complete`

### Create a task

```bash
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"text":"Write README","status":"pending"}'
```

### Update status

```bash
curl -X PUT "http://localhost:8000/tasks/status/1?status=doing"
```

### Edit a task

```bash
curl -X PUT http://localhost:8000/tasks/edit/1 \
  -H "Content-Type: application/json" \
  -d '{"id":1,"text":"Clean bedroom","status":"doing"}'
```

### Delete a task

```bash
curl -X DELETE http://localhost:8000/tasks/1
```

## Development Commands

### Frontend

```bash
cd frontend
npm run dev
npm run build
npm run lint
npm run preview
```

### Backend

```bash
cd backend
uv sync
uv run uvicorn backend.main:app --reload
```

Backend syntax compilation:

```bash
cd backend
uv run python -m compileall -q src
```

## Current Persistence Status

The project includes SQLAlchemy and PostgreSQL dependencies plus `db.py`, but database-backed task operations have not been implemented yet:

- `tasks_data` remains the source of truth.
- Changes disappear when the backend process restarts.
- `db_model.py` is currently empty.
- No database tables or migrations are configured.
- The API does not yet use the SQLAlchemy session.

Completing persistence requires defining an ORM task model, creating database tables or migrations, and replacing the in-memory CRUD operations with SQLAlchemy queries.

## Known Limitations

- No authentication or per-user task ownership
- No automated backend or frontend tests
- No persistent database storage yet
- CORS allows all origins
- The in-memory store is reset after a backend restart
- Status updates do not currently return a Pydantic validation response for arbitrary status strings
