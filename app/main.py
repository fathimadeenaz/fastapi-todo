
from fastapi import FastAPI
from .database import Base, engine
from . import models
from routers.todos import router as todo_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Todo API",
    description="A REST API for managing tasks.",
    version="1.0.0"
)

app.include_router(todo_router)