from pydantic import BaseModel


# ✅ Register schema
class UserCreate(BaseModel):
    email: str
    password: str


# ✅ Login schema
class UserLogin(BaseModel):
    email: str
    password: str


# 🔥 Token response (UPDATED)
class Token(BaseModel):
    access_token: str
    refresh_token: str   # 🆕 added
    token_type: str = "bearer"