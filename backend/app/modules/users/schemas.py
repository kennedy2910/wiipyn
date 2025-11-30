from pydantic import BaseModel, EmailStr


# ---------------------------
# USER CREATION
# ---------------------------
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


# ---------------------------
# LOGIN
# ---------------------------
class LoginSchema(BaseModel):
    email: EmailStr
    password: str


# ---------------------------
# OUTPUT USER
# ---------------------------
class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        from_attributes = True  # pydantic v2 replacement for orm_mode


# ---------------------------
# TOKEN RESPONSE
# ---------------------------
class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"


