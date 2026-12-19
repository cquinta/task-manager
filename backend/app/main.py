from fastapi import FastAPI

from .routers import tasks

app = FastAPI(
    title="Task Manager API",
    version="0.1.0",
    description="API do gerenciador de tarefas (projeto de estudo em SDD).",
)

app.include_router(tasks.router)


@app.get("/health", operation_id="health_check", tags=["health"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}
