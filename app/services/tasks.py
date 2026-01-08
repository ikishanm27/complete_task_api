from sqlalchemy.orm import Session
from app.schemas.tasks import addTask
from app.models import Task

def addtask(task: addtask, db:Session):
    new_task=Task(**task.dict())  
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

def showtask(page: int, limit:int, db:Session):
    offset=(page-1)*limit
    tasks=db.query(Task).offset(offset).limit(limit).all()
    total=db.query(Task).count()

    return {
        "page":page,
        "limit":limit,
        "total":total,
        "data":tasks
    
    }