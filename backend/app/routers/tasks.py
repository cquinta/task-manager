import uuid

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from .. import models, schemas
from ..database import get_db

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post(
    "",
    response_model=schemas.Task,
    status_code=status.HTTP_201_CREATED,
    operation_id="create_task",
)
def create_task(payload: schemas.TaskCreate, db: Session = Depends(get_db)):
    task = models.Task(**payload.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


@router.get("", response_model=list[schemas.Task], operation_id="list_tasks")
def list_tasks(
    status_filter: schemas.TaskStatus | None = Query(default=None, alias="status"),
    db: Session = Depends(get_db),
):
    stmt = select(models.Task)
    if status_filter is not None:
        stmt = stmt.where(models.Task.status == status_filter.value)
    return db.scalars(stmt.order_by(models.Task.created_at)).all()


@router.get("/{task_id}", response_model=schemas.Task, operation_id="get_task")
def get_task(task_id: uuid.UUID, db: Session = Depends(get_db)):
    task = db.get(models.Task, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return task


@router.put("/{task_id}", response_model=schemas.Task, operation_id="update_task")
def update_task(
    task_id: uuid.UUID, payload: schemas.TaskUpdate, db: Session = Depends(get_db)
):
    task = db.get(models.Task, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task


@router.delete(
    "/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    operation_id="delete_task",
)
def delete_task(task_id: uuid.UUID, db: Session = Depends(get_db)):
    task = db.get(models.Task, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    db.delete(task)
    db.commit()
