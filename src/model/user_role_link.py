from typing import Optional
from sqlmodel import Field, SQLModel

class UserRoleLink(SQLModel, table=True):
    __tablename__ = "user_role_link"

    # ID 主键
    id: Optional[int] = Field(default=None, primary_key=True)
    
    # 用户ID (逻辑关联，不使用 foreign_key)
    user_id: int = Field(index=True, description="关联的用户ID")
    
    # 角色ID (逻辑关联，不使用 foreign_key)
    role_id: int = Field(index=True, description="关联的角色ID")