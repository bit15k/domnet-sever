from typing import Optional
from sqlmodel import Field, SQLModel

class UserPermissionLink(SQLModel, table=True):
    __tablename__ = "user_permission_link"
    
    # 自增主键 ID
    id: Optional[int] = Field(default=None, primary_key=True)
    
    # 外键：指向用户表 ID
    user_id: int = Field(foreign_key="user.id")
    
    # 外键：指向权限表 ID
    permission_id: int = Field(foreign_key="permission.id")