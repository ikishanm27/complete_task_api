from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.schemas.tasks import addTask,showTask
from app.services.tasks import addtask as add_task_service, showtask as show_task_service
from app.db import get_db
from app.oauth2 import get_current_user
from app.checkrole import require_admin



task=APIRouter(prefix="/task")

@task.post("/add")
def addtask(task : addTask, db:Session = Depends(get_db)):
    return add_task_service(task, db)

@task.get("/show")
def showtask(page: int = 1, limit: int = 5, db: Session = Depends(get_db),admin=Depends(require_admin)):
    return show_task_service(page, limit, db)