from fastapi import FastAPI, Depends
from app.database.database import *
from sqlalchemy.orm import Session
from app.router.use_router import router


BASE.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)
