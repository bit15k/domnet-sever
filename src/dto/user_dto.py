# src/dto/user_dto.py
from pydantic import BaseModel
from typing import Optional

class LoginRequest(BaseModel):
    """登录请求 DTO"""
    username: str
    password: str

class UserCreateRequest(BaseModel):
    """创建用户请求 DTO"""
    username: str
    password: str
    nickname: Optional[str] = None