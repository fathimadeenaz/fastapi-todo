
from sqlalchemy.orm import Session
from .models import Todo
from .schemas import TodoCreate, TodoUpdate

def create_todo(db: Session, todo_data: TodoCreate):
    todo = Todo(title=todo_data.title)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo

def get_all_todos(db: Session):
    return db.query(Todo).order_by(Todo.created_at.desc()).all()

def get_todo_by_id(db: Session, todo_id: int):
    return db.query(Todo).filter(Todo.id == todo_id).first()

def update_todo(
    db: Session,
    todo: Todo,
    todo_data: TodoUpdate
):
    update_data = todo_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(todo, field, value)
    db.commit()
    db.refresh(todo)
    return todo

def delete_todo(db: Session, todo: Todo):
    db.delete(todo)
    db.commit()