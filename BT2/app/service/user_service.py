from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.user import UserModel
from app.schemas.user import UserCreate, UserLogin
from app.core.security import hash_password, verify_password, create_access_token


def create_user(db: Session, user: UserCreate):
    existing_user = (
        db.query(UserModel).filter(UserModel.username == user.username).first()
    )

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Username đã tồn tại"
        )

    hashed_password = hash_password(user.password)

    new_user = UserModel(
        username=user.username, password=hashed_password, role=user.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def login_user(db: Session, user: UserLogin):
    db_user = db.query(UserModel).filter(UserModel.username == user.username).first()

    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Thông tin đăng nhập không chính xác",
        )

    if not verify_password(user.password, db_user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Thông tin đăng nhập không chính xác",
        )

    token = create_access_token(username=db_user.username, role=db_user.role)

    return {"access_token": token, "token_type": "bearer"}
