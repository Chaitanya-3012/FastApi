from sqlalchemy import CheckConstraint, Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Task(Base):
    __tablename__ = "tasks"
    __table_args__ = (
        CheckConstraint(
            "status IN ('pending', 'doing', 'complete')",
            name="ck_task_status",
        ),
        CheckConstraint(
            "length(trim(text)) > 0",
            name="ck_task_text_not_empty",
        ),
    )
    id = Column(Integer, primary_key=True, autoincrement=True)
    text = Column(String, nullable=False)
    status = Column(String, default="pending", server_default="pending", nullable=False)
