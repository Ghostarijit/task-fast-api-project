from fastapi import FastAPI
from app.src.core.database import Base, engine
from app.src.views.task_view import router as task_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task API - Production Setup")
app.include_router(task_router)

@app.get("/")
def root():
    return {"status": "ok"}
