from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel

from src.schemas.auth import UserCreate, UserLogin
from src.services.auth_service import register_user, login_user, fake_users
from src.core.security import decode_access_token, create_access_token
from src.core.permissions import require_role   # 🆕 IMPORT

router = APIRouter(prefix="/auth", tags=["Auth"])

# 🔐 OAuth2 setup
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


# ✅ Register
@router.post("/register")
async def register(data: UserCreate):
    return await register_user(data)


# ✅ Login
@router.post("/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    data = UserLogin(
        email=form_data.username,
        password=form_data.password
    )

    result = await login_user(data)

    if not result:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return result


# 🆕 Refresh Request Schema
class RefreshRequest(BaseModel):
    refresh_token: str


# 🆕 Refresh API (🔥 FIXED with role)
@router.post("/refresh")
async def refresh_token(data: RefreshRequest):
    payload = decode_access_token(data.refresh_token)

    if not payload:
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    new_access_token = create_access_token({
        "sub": payload["sub"],
        "role": payload.get("role")   # 🆕 IMPORTANT
    })

    return {
        "access_token": new_access_token
    }


# 🔐 Get current user from token
def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = decode_access_token(token)

    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")

    return payload["sub"]


# ✅ Protected route
@router.get("/me")
async def get_me(current_user: str = Depends(get_current_user)):
    return {"email": current_user}


# 🔥 ADMIN ONLY ROUTE
@router.get("/admin-only")
async def admin_only(user=Depends(require_role(["admin"]))):
    return {"msg": "Welcome Admin"}


# 🔥 GET ALL USERS (ADMIN ONLY)
@router.get("/users")
async def get_users(user=Depends(require_role(["admin"]))):
    return list(fake_users.values())