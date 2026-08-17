from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.user import *
from app.schemas.user import UserCreate, UserLogin
from app.service.user_service import create_user, login_user
from app.core.security import verify_token


router = APIRouter(prefix="/api/v1", tags=["Authentication"])

security = HTTPBearer()


# =========================
# ĐĂNG KÝ
# =========================
@router.post("/medical/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    return create_user(db=db, user=user)


# =========================
# ĐĂNG NHẬP
# =========================
@router.post("/medical/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    return login_user(db=db, user=user)


# =========================
# KIỂM TRA TOKEN
# =========================
def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials

    payload = verify_token(token)

    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token không hợp lệ hoặc đã hết hạn",
        )

    return payload


# =========================
# TẠO ĐƠN THUỐC
# CHỈ DOCTOR
# =========================
@router.post("/prescriptions")
def create_prescription(current_user: dict = Depends(get_current_user)):
    role = current_user.get("role")

    if role != "doctor":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Không đủ quyền hạn"
        )

    return {"message": "Tạo đơn thuốc thành công", "doctor": current_user.get("sub")}


# =========================
# XEM ĐƠN THUỐC
# DOCTOR + PHARMACIST
# =========================
@router.get("/prescriptions/view")
def view_prescription(current_user: dict = Depends(get_current_user)):
    role = current_user.get("role")

    if role not in ["doctor", "pharmacist"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Không đủ quyền hạn"
        )

    return {
        "message": "Xem đơn thuốc thành công",
        "username": current_user.get("sub"),
        "role": role,
    }
