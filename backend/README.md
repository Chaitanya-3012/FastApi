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

- Node.js `^20.19.0` or `>=22.12.0` and npm — required by Vite 8
- Python 3.14 or newer
- PostgreSQL 14 or newer, installed **and running**
- [`uv`](https://docs.astral.sh/uv/) for backend dependency management

## Database Setup

Installing PostgreSQL does not create the database. The backend only creates the `tasks` table; it connects to a database that must already exist. Complete these steps before starting the backend.

### 1. Install and start PostgreSQL

Use the commands for your operating system in [Platform Notes](#platform-notes).

Confirm the client is available:

```bash
psql --version
```

### 2. Create the `practice` database

The commands differ by platform because default authentication differs.

**Windows** (PowerShell, typical installer setup):

```powershell
psql -U postgres -c "CREATE DATABASE practice;"
```

If `psql` is not on `PATH`:

```powershell
& "C:\Program Files\PostgreSQL\18\bin\psql.exe" -U postgres -c "CREATE DATABASE practice;"
```

**macOS** (Homebrew; the superuser is your macOS username, not `postgres`):

```bash
createdb practice
```

**Linux** (Debian/Ubuntu):

```bash
sudo -u postgres createdb practice
```

**Any platform**, inside `psql`:

```sql
CREATE DATABASE practice;
```

Notes:

- The command prints nothing on success.
- Running it again returns `ERROR: database "practice" already exists`, which is safe to ignore.
- Use `practice` for the application. `practice_test` is reserved for the test suite.

### 3. Verify the database exists

**Windows**:

```powershell
psql -U postgres -d practice -c "SELECT current_database();"
```

**macOS** (omit `-U postgres` if you created the database with `createdb`):

```bash
psql -d practice -c "SELECT current_database();"
```

**Linux** (peer authentication requires the `postgres` system user):

```bash
sudo -u postgres psql -d practice -c "SELECT current_database();"
```

The output must include `practice`. If this fails, the backend will also fail at startup.

### 4. Create `backend/.env`

Copy the template:

```bash
cp backend/.env.example backend/.env
```

On Windows PowerShell:

```powershell
Copy-Item backend\.env.example backend\.env
```

Replace the placeholders with your own values:

```dotenv
db_url=postgresql+psycopg2://USER:PASSWORD@localhost:5432/practice
```

- `USER` and `PASSWORD` are your PostgreSQL credentials.
- `localhost:5432` is the default host and port; change them if your server uses different values.
- `practice` must match the database you created.
- The key must be lowercase `db_url`; `backend/src/backend/db.py` reads that exact name.
- If the password contains `@`, `:`, `/`, or `?`, percent-encode it (`@` becomes `%40`).

The root `.gitignore` excludes `.env` and `.env.*` while keeping `.env.example`; never commit credentials.

### 5. Check the connection before starting the backend

```bash
cd backend
uv run python -c "from backend.db import engine; print(engine.url)"
```

This loads `backend/.env` and prints the target host and database with the password masked. The first run also installs the backend dependencies. If it raises an error, fix the database or credentials before continuing.

## Platform Notes

These are the only OS-specific steps. Everything after this section is the same on every platform.

### Windows

PostgreSQL is installed with the EDB installer. During installation:

- Set and remember the `postgres` superuser password.
- Keep the default port `5432` unless it is already in use.
- The Windows service (for example `postgresql-x64-18`) starts automatically.

Find `psql` if it is not on `PATH`:

```powershell
Get-ChildItem "C:\Program Files\PostgreSQL" -Directory
```

Then use `C:\Program Files\PostgreSQL\<version>\bin\psql.exe`.

### macOS

Homebrew:

```bash
brew install postgresql@18
brew services start postgresql@18
export PATH="/opt/homebrew/opt/postgresql@18/bin:$PATH"
```

Homebrew creates a superuser named after your macOS account, not `postgres`. Create the database and configure `.env` with that account:

```bash
createdb practice
```

```dotenv
db_url=postgresql+psycopg2://YOUR_MAC_USERNAME@localhost:5432/practice
```

If your setup requires a password, include it:

```dotenv
db_url=postgresql+psycopg2://YOUR_MAC_USERNAME:YOUR_PASSWORD@localhost:5432/practice
```

Postgres.app is an alternative. Make sure only one PostgreSQL instance uses port `5432`.

### Linux (Debian/Ubuntu)

```bash
sudo apt update
sudo apt install postgresql
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

The `postgres` role has no password by default, and TCP connections to `localhost` require one:

```bash
sudo -u postgres psql -c "ALTER USER postgres PASSWORD 'yourpassword';"
sudo -u postgres createdb practice
```

Then use that password in `backend/.env`.

On some platforms `uv sync` builds `psycopg2` from source. In that case, install the PostgreSQL client headers first (`sudo apt install libpq-dev` on Debian/Ubuntu). If a prebuilt wheel is available, this is not required.

## Setup

Complete [Database Setup](#database-setup) before these steps.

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

This is a separate database from `practice`. Create it the same way, substituting the name:

```bash
createdb practice_test
```

Inside `psql`, or on Windows:

```sql
CREATE DATABASE practice_test;
```

```powershell
psql -U postgres -c "CREATE DATABASE practice_test;"
```

On Debian/Ubuntu:

```bash
sudo -u postgres createdb practice_test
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

### `database "practice" does not exist`

The database was never created. Installing PostgreSQL is not enough; run the creation command in [Database Setup](#database-setup).

### `role "postgres" does not exist`

On macOS Homebrew installations, the superuser is your macOS username. Create the database with `createdb practice` and use that username in `db_url`.

To create a `postgres` role instead:

```bash
createuser -s postgres
```

### `password authentication failed for user "postgres"`

The password in `backend/.env` does not match the one PostgreSQL expects.

On Debian/Ubuntu, reset it:

```bash
sudo -u postgres psql -c "ALTER USER postgres PASSWORD 'yourpassword';"
```

On Windows, use the password chosen during installation.

### `connection refused` on port `5432`

PostgreSQL is installed but not running, or it listens on a different port. Start the service for your OS (see [Platform Notes](#platform-notes)) and confirm the port in `db_url`.

### `psql` is not recognized

`psql` is not on `PATH`. Use the full executable path (see Windows in [Platform Notes](#platform-notes)) or add PostgreSQL's `bin` directory to `PATH`.

### `pg_config executable not found` during `uv sync`

`psycopg2` is building from source and cannot find the PostgreSQL client headers. Install them (`sudo apt install libpq-dev` on Debian/Ubuntu, `brew install postgresql@18` on macOS), or use `psycopg2-binary` instead of `psycopg2`.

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
