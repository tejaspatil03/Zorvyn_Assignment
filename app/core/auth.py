from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt
from app.models.user import Role

# Mock secret key
SECRET_KEY = "mock_secret_key"
ALGORITHM = "HS256"

security = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("user_id")
        role: str = payload.get("role")
        if user_id is None or role is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
        return {"user_id": user_id, "role": role}
    except (jwt.PyJWTError, jwt.DecodeError, Exception) as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

def require_role(required_roles: list[Role]):
    def role_checker(current_user: dict = Depends(get_current_user)):
        user_role = Role(current_user["role"])
        if user_role not in required_roles:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Forbidden")
        return current_user
    return role_checker

# Specific dependencies
require_viewer = require_role([Role.VIEWER, Role.ANALYST, Role.ADMIN])
require_analyst = require_role([Role.ANALYST, Role.ADMIN])
require_admin = require_role([Role.ADMIN])