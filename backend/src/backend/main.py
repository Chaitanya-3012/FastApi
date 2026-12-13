from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm.session import Session

from .db import engine, session
from .db_model import Base
from .db_model import Task as TaskDB
from .models import Task

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
            "http://localhost:5173",
            "http://127.0.0.1:5173",
        ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
tasks_data = [
    Task(id=1, text="Clean Room", status="pending"),
    Task(id=2, text="Study for Exam", status="complete"),
    Task(id=3, text="Workout", status="doing"),
]
Base.metadata.create_all(bind=engine)
def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    try:
        count = db.query(TaskDB).count()

        if count == 0:
            for task in tasks_data:
                db.add(TaskDB(text=task.text, status=task.status))

            db.commit()
    finally:
        db.close()


init_db()

# default
@app.get("/")
def greet():
    return {"message": "Hello, Frontend!"}


# read
@app.get("/tasks")
def get_tasks(db : Session = Depends(get_db)):
    db_tasks = db.query(TaskDB).all()
    return db_tasks


# create
@app.post("/tasks", response_model=Task)
def create_task(task: Task, db: Session = Depends(get_db)):
    db_task = TaskDB(text=task.text, status=task.status)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


# update task
@app.put("/tasks/{id}", response_model=Task)
def update_task(id: int, task: Task, db: Session = Depends(get_db)):
    db_task = db.get(TaskDB, id)
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    db_task.text = task.text
    db_task.status = task.status

    db.commit()
    db.refresh(db_task)
    return db_task

# delete
@app.delete("/tasks/{id}")
def delete_task(id: int, db: Session = Depends(get_db)):
    db_task = db.get(TaskDB, id)
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(db_task)
    db.commit()
    return {"message": "Task deleted successfully."}
