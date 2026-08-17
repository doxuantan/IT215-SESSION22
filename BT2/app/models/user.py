from app.database.database import *
from sqlalchemy import Column, Integer, String


class UserModel(BASE):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String(100), unique=True)
    password = Column(String(100))
    role = Column(String(20))
