from sqlalchemy import Column, Integer, String, Boolean, DateTime, func
from sqlalchemy.orm import Session
from app.src.core.database import Base

class Task(Base):
    __tablename__ = "task"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(String(500))
    is_completed = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    @classmethod
    def create(cls, db: Session, title: str, description: str = None):
        task = cls(title=title, description=description)
        db.add(task)
        db.commit()
        db.refresh(task)
        return task

    @classmethod
    def get_by_id(cls, db: Session, task_id: int):
        return db.query(cls).filter(cls.id == task_id).first()

    @classmethod
    def get_all(cls, db: Session):
        return db.query(cls).all()

    @classmethod
    def update(cls, db: Session, task_id: int, **kwargs):
        task = cls.get_by_id(db, task_id)
        if not task:
            return None
        for key, value in kwargs.items():
            if hasattr(task, key):
                setattr(task, key, value)
        db.commit()
        db.refresh(task)
        return task

    @classmethod
    def delete(cls, db: Session, task_id: int):
        task = cls.get_by_id(db, task_id)
        if not task:
            return False
        db.delete(task)
        db.commit()
        return True
