from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.database.database import *
from app.models.user import *
from app.schemas.user import *
from app.service.user_service import *
from app.core.security import verify_token


router = APIRouter(prefix="/api", tags=["Authentication"])

security = HTTPBearer()


@router.get("/")
def get_root():
    return {"message": "kết nối thành công tới server"}


@router.post("/register")
def add_user(user: userCreate, db: Session = Depends(get_db)):
    result = create_user(user=user, db=db)
    return result


@router.post("/login")
def login(user: userLogin, db: Session = Depends(get_db)):
    return login_user(db=db, user=user)


@router.get("/profile")
def profile(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials

    payload = verify_token(token)

    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token"
        )

    username = payload.get("sub")

    if not username:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token"
        )

    return {"message": f"Welcome, {username}!"}
