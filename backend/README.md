# Task Manager

A full-stack task management application built with React and FastAPI.

The frontend provides task creation, editing, deletion, completion tracking, and an in-progress status. The backend exposes a REST API backed by PostgreSQL.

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
- PostgreSQL
- `psycopg2`
- python-dotenv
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
│   │   ├── models.py     # Pydantic task model and validation
│   │   ├── db.py         # SQLAlchemy engine and session factory
│   │   └── db_model.py   # SQLAlchemy task table model
│   ├── pyproject.toml
│   └── README.md
└── .gitignore
```

## Prerequisites

- Node.js and npm
- Python 3.14 or newer
- PostgreSQL
- [`uv`](https://docs.astral.sh/uv/) for backend dependency management

## Database Setup

Create a PostgreSQL database:

```sql
CREATE DATABASE practice;
```

Create `backend/.env`:

```dotenv
db_url=postgresql+psycopg2://USER:PASSWORD@localhost:5432/practice
```

Use the username, password, host, port, and database name for your PostgreSQL instance. The `db_url` key is read directly by `backend/src/backend/db.py`.

The shared `.gitignore` excludes `.env` and `.env.local`; never commit credentials.

If PostgreSQL runs in Docker, map the container's `5432` port to a free host port and use that host port in `db_url`.

## Setup

### 1. Start the backend

```bash
cd backend
uv sync
uv run uvicorn backend.main:app --reload
```

The API is available at <http://localhost:8000>. Interactive documentation is available at:

- Swagger UI: <http://localhost:8000/docs>
- ReDoc: <http://localhost:8000/redoc>

At startup, the backend creates the `tasks` table if it does not exist. If the table is empty, it inserts the three sample tasks.

### 2. Start the frontend

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Vite normally serves the frontend at <http://localhost:5173>.

## Frontend Environment

The frontend uses `http://localhost:8000` by default. To override it, create `frontend/.env`:

```dotenv
VITE_API_BASE=http://localhost:8000
```

## API Endpoints

| Method | Route | Description |
| --- | --- | --- |
| `GET` | `/` | Returns a backend greeting |
| `GET` | `/tasks` | Lists all tasks |
| `POST` | `/tasks` | Creates a task |
| `PUT` | `/tasks/{id}` | Updates task text and status |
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

`text` is required, trimmed, and must not be empty. If `status` is omitted when creating a task, it defaults to `pending`.

### Create a task

```bash
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"text":"Write README","status":"pending"}'
```

### Update a task

`PUT /tasks/{id}` expects the complete task fields:

```bash
curl -X PUT http://localhost:8000/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"id":1,"text":"Clean bedroom","status":"doing"}'
```

### Delete a task

```bash
curl -X DELETE http://localhost:8000/tasks/1
```

Deleting or updating a missing task returns `404`.

## Database Schema

The `tasks` table contains:

```text
id       INTEGER PRIMARY KEY
text     VARCHAR NOT NULL
status   VARCHAR NOT NULL DEFAULT 'pending'
```

The table enforces:

- `status IN ('pending', 'doing', 'complete')`
- `length(trim(text)) > 0`

The primary key uses a PostgreSQL sequence for generated IDs. The sample tasks in `main.py` are used only to seed an empty database.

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

## Testing

The backend uses `pytest` with FastAPI's test client.

### Create the test database

```sql
CREATE DATABASE practice_test;
```

### Configure the test database

Create `backend/.env.test`:

```dotenv
TEST_DB_URL=postgresql+psycopg2://USER:PASSWORD@localhost:5432/practice_test
```

Do not commit `.env.test`. The root `.gitignore` excludes `.env.*` files.

The test fixtures drop and recreate the tables before each test. They also refuse to run unless the configured database name ends in `_test`, which prevents accidentally deleting development data.

### Run the tests

```bash
cd backend
uv run pytest -q
```

Test files live in `backend/tests/` and cover the API root, task listing, creation, default status, text validation, invalid status, updates, deletion, and missing-task `404` responses.

## Troubleshooting

### `ModuleNotFoundError: No module named 'psycopg'`

The URL is selecting psycopg 3, but only `psycopg2` is installed.

Use the explicit psycopg2 driver:

```dotenv
db_url=postgresql+psycopg2://USER:PASSWORD@localhost:5432/practice
```

Or install psycopg 3 and use `postgresql+psycopg://`:

```bash
uv add "psycopg[binary]"
```

### Duplicate primary-key errors

If rows were inserted with explicit IDs, reset the sequence:

```sql
SELECT setval(
  pg_get_serial_sequence('tasks', 'id'),
  COALESCE((SELECT MAX(id) FROM tasks), 0) + 1,
  false
);
```

## Known Limitations

- No authentication or per-user task ownership
- Backend tests exist, but there are no frontend tests yet
- No Alembic migrations; schema changes require manual SQL or recreating the table
- CORS allows all origins
- `PUT /tasks/{id}` requires the complete task object rather than a partial update
