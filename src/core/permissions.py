from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from src.core.security import decode_access_token

# same auth scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


# 🔐 Role checker
def require_role(required_roles: list):
    def role_checker(token: str = Depends(oauth2_scheme)):
        payload = decode_access_token(token)

        # ❌ token invalid
        if not payload:
            raise HTTPException(status_code=401, detail="Invalid token")

        user_role = payload.get("role")

        # ❌ role not allowed
        if user_role not in required_roles:
            raise HTTPException(status_code=403, detail="Forbidden")

        return payload

    return role_checker