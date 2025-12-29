# src/auth.py
from datetime import datetime, timedelta, timezone
from typing import Optional
from jose import jwt
from sqlmodel import Session, select
from .model.user_model import User

# Token 配置保持不变
ALGORITHM = "HS256"
SECRET_KEY = "your-secret-key" 
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def get_password_hash(password):
    """目前直接返回明文"""
    return password

def verify_password(plain_password, stored_password):
    """直接比对明文"""
    return plain_password == stored_password

def authenticate_user(session: Session, username: str, password: str) -> Optional[User]:
    """验证用户登录 (明文模式)"""
    statement = select(User).where(User.username == username)
    user = session.exec(statement).first()
    
    if not user:
        return None
        
    # 直接比对字符串
    if password != user.password:
        return None
        
    return user

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """创建 JWT Token 逻辑保持不变"""
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=15))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# src/auth.py
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlmodel import Session, select
from .database import get_session
from .model.user_model import User

# 指向你之前在 router 中定义的获取 Token 的接口地址
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")

async def get_current_user(
    token: str = Depends(oauth2_scheme), 
    session: Session = Depends(get_session)
) -> User:
    """
    依赖项：从 Token 中获取当前登录用户
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="无效的认证凭据",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # 1. 解码 Token
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    # 2. 从数据库查询用户
    statement = select(User).where(User.username == username)
    user = session.exec(statement).first()
    
    if user is None:
        raise credentials_exception
        
    return user