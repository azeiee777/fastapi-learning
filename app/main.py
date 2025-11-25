from fastapi import FastAPI
from .routers import tasks


app = FastAPI(title="Todo App - Abdul")

app.include_router(tasks.router)

@app.get("/health")
def health():
    return "OK!"