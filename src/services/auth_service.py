from src.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token
)

# ⚠️ Temporary DB (in-memory)
fake_users = {}


# ✅ Register User
async def register_user(data):
    hashed_password = hash_password(data.password)

    # 🔥 FIX: role logic
    role = "admin" if "admin" in data.email else "user"

    fake_users[data.email] = {
        "email": data.email,
        "password": hashed_password,
        "role": role
    }

    return {"msg": "User registered"}


# ✅ Login User
async def login_user(data):
    user = fake_users.get(data.email)

    # ❌ User இல்ல
    if not user:
        return None

    # ❌ Password wrong
    if not verify_password(data.password, user["password"]):
        return None

    # ✅ Tokens create
    access_token = create_access_token({
        "sub": user["email"],
        "role": user["role"]   # 🔥 MUST
    })

    refresh_token = create_refresh_token({
        "sub": user["email"],
        "role": user["role"]   # 🔥 MUST
    })

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }