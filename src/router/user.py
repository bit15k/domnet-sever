# src/router/user.py
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session, select
from datetime import timedelta

from ..database import get_session
from ..model.user_model import User
from ..auth import authenticate_user, create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES,get_current_user
from ..service.user_service import UserService

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/token")
async def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    session: Session = Depends(get_session)
):
    """
    登录并获取 JWT Token
    """
    # 1. 验证用户身份
    # 注意：authenticate_user 内部应调用 verify_password 处理哈希比对
    user = authenticate_user(session, form_data.username, form_data.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # 2. 设置 Token 过期时间
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    # 3. 生成 Token
    # 通常把 username 或 user_id 作为 sub (Subject) 写入 payload
    access_token = create_access_token(
        data={"sub": user.username}, 
        expires_delta=access_token_expires
    )

    # 4. 返回符合 OAuth2 标准的格式
    return {
        "access_token": access_token, 
        "token_type": "bearer"
    }

@router.get("/me")
async def get_my_info(
    current_user: User = Depends(get_current_user), 
    session: Session = Depends(get_session)
):
    # 获取完整的授权上下文
    auth_context = UserService.get_user_auth_context(session, current_user.id)
    if not auth_context:
        raise HTTPException(status_code=404, detail="未找到用户信息")
    
    return auth_context