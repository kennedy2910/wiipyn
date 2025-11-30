from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .schemas import UserCreate, UserOut, TokenOut, LoginSchema
from .service import create_user_service, authenticate
from app.core.auth import create_access_token, get_current_user
from app.core.database import SessionLocal

router = APIRouter(prefix="/auth", tags=["Auth"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ----------------------------------------------
# REGISTER
# ----------------------------------------------
@router.post("/register", response_model=UserOut)
def register(data: UserCreate, db: Session = Depends(get_db)):
    user = create_user_service(data, db)
    return user


# ----------------------------------------------
# LOGIN
# ----------------------------------------------
@router.post("/login", response_model=TokenOut)
def login(data: LoginSchema, db: Session = Depends(get_db)):
    user = authenticate(data.email, data.password, db)
    if not user:
        raise HTTPException(401, "Email ou senha incorretos")

    token = create_access_token({"sub": str(user.id)})
    return TokenOut(access_token=token)


# ----------------------------------------------
# CURRENT USER
# ----------------------------------------------
@router.get("/me", response_model=UserOut)
def me(current_user=Depends(get_current_user)):
    return current_user
