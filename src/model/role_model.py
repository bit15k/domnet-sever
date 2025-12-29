from typing import Optional
from sqlmodel import Field, SQLModel

class Role(SQLModel, table=True):
    __tablename__ = "role"

    # ID 自增主键
    id: Optional[int] = Field(default=None, primary_key=True)
    
    # 角色代码标识 (例如: "admin", "user")
    code: str = Field(index=True, unique=True, description="角色代码标识")
    
    # 角色名称 (例如: "管理员", "普通用户")
    name: str = Field(description="角色名称")
    
    # 权限描述 (对应图片中的描述字段)
    description: Optional[str] = Field(default=None, description="角色描述")