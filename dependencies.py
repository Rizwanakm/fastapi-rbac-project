from fastapi import Depends, HTTPException
from jose import jwt
from fastapi.security import HTTPBearer
from models import RoleEnum
from utils.security import SECRET_KEY, ALGORITHM

security = HTTPBearer()

def get_current_user(token=Depends(security)):

    payload = jwt.decode(token.credentials, SECRET_KEY, algorithms=[ALGORITHM])

    return payload