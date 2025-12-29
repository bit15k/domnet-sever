from typing import Optional
from sqlmodel import Field, SQLModel
from pydantic import BaseModel

class User(SQLModel, table=True):
    __tablename__ = "user"  # 对应图片中的“用户表”

    # 设置为自增主键，default=None 确保创建时无需手动输入
    id: Optional[int] = Field(default=None, primary_key=True)
    
    # 用户名 (用户名)
    username: str = Field(index=True, unique=True, description="用户名")
    
    # 用户密码 (用户密码) - 实际开发中建议存储哈希后的值
    password: str = Field(description="用户密码")
    
    # 用户昵称 (用户昵称)
    nickname: Optional[str] = Field(default=None, description="用户昵称")

