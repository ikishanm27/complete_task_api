from pydantic import BaseModel

class addTask(BaseModel):
    title:str
    status:str | None="pending"
    desc: str | None=None

class showTask(BaseModel):
    title:str
    Status:str
    desc:str