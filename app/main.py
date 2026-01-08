from fastapi import FastAPI
from app.router.user import user
from app.router.tasks import task
from app.db import Base,engine

# Base.metadata.drop_all(bind=engine)
# Base.metadata.create_all(bind=engine)
app=FastAPI()

app.include_router(user)
app.include_router(task)


# @app.get("/")
# def root():
#     return{
#         "message":"root is working fine"
#     }
