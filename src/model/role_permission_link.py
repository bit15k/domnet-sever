from typing import Optional
from sqlmodel import Field, SQLModel

class RolePermissionLink(SQLModel, table=True):
    __tablename__ = "role_permission_link"

    # ID 主键
    id: Optional[int] = Field(default=None, primary_key=True)
    
    # 权限ID (逻辑关联，不使用 foreign_key)
    permission_id: int = Field(index=True, description="关联的权限ID")
    
    # 角色ID (逻辑关联，不使用 foreign_key)
    role_id: int = Field(index=True, description="关联的角色ID")