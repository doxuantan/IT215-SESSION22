from app.schemas.user import *
from sqlalchemy.orm import Session
from app.models.user import *
from fastapi import HTTPException, status
from app.core.security import *


def create_user(db: Session, user: userCreate):
    exits_user = db.query(UserModel).filter(UserModel.username == user.username).first()
    if exits_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="username đã  tồn tại"
        )

    hased_password = hash_password(user.password)

    new_user = UserModel(username=user.username, password=hased_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def login_user(db: Session, user: userLogin):
    db_user = db.query(UserModel).filter(UserModel.username == user.username).first()

    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )

    if not verify_password(user.password, db_user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )

    token = create_access_token(db_user.username)

    return {"access_token": token, "token_type": "bearer"}
