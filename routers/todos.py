
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app import crud
from app.database import get_db
from app.schemas import TodoCreate, TodoUpdate, TodoResponse

router = APIRouter(
    prefix="/todos",
    tags=["Todos"]
)

@router.post(
    "/",
    response_model=TodoResponse,
    status_code=status.HTTP_201_CREATED
)
def create_todo(
    todo_data: TodoCreate,
    db: Session = Depends(get_db)
):
    return crud.create_todo(db, todo_data)

@router.get(
    "/",
    response_model=list[TodoResponse]
)
def get_all_todos(
    db: Session = Depends(get_db)
):
    return crud.get_all_todos(db)

@router.get(
    "/{todo_id}",
    response_model=TodoResponse
)
def get_todo(
    todo_id: int,
    db: Session = Depends(get_db)
):
    todo = crud.get_todo_by_id(db, todo_id)

    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Todo with ID {todo_id} not found."
        )
    return todo

@router.patch(
    "/{todo_id}",
    response_model=TodoResponse
)
def update_todo(
    todo_id: int,
    todo_data: TodoUpdate,
    db: Session = Depends(get_db)
):
    todo = crud.get_todo_by_id(db, todo_id)
    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Todo with ID {todo_id} not found."
        )
    if not todo_data.model_fields_set:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="At least one field must be provided."
        )
    return crud.update_todo(db, todo, todo_data)

@router.delete(
    "/{todo_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_todo(
    todo_id: int,
    db: Session = Depends(get_db)
):
    todo = crud.get_todo_by_id(db, todo_id)
    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Todo with ID {todo_id} not found."
        )
    crud.delete_todo(db, todo)