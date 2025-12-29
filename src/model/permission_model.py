from typing import Optional
from sqlmodel import Field, SQLModel

class Permission(SQLModel, table=True):
    __tablename__ = "permission"

    # ID 自增主键
    id: Optional[int] = Field(default=None, primary_key=True)
    
    # 权限代码标识 (例如: "user:create", "user:delete")
    code: str = Field(index=True, unique=True, description="权限代码标识")
    
    # 权限名称 (例如: "创建用户", "删除用户")
    name: str = Field(description="权限名称")
    
    # 权限描述 (对权限功能的详细说明)
    description: Optional[str] = Field(default=None, description="权限描述")