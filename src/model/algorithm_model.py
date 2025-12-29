from typing import Optional
from sqlmodel import SQLModel, Field
from sqlmodel import SQLModel, Field, Text, Column # 导入 Text
import uuid

class Algorithm(SQLModel, table=True):
    __tablename__ = "algorithms"

    # id 唯一标识 (SQLModel 中使用 Field 定义主键)
    # 使用 default_factory 自动生成 UUID 字符串
    id: str = Field(
        default_factory=lambda: str(uuid.uuid4()), 
        primary_key=True, 
        index=True,
        max_length=50
    )
    
    # 算法标识 (例如: 'merge_mass_intensity')
    algorithm_tag: str = Field(unique=True, nullable=False, max_length=100)
    
    # 算法名称
    name: str = Field(nullable=False, max_length=100)
    
    # 修改这里：使用 sa_type=Text() 替代 sa_column_kwargs
    description: Optional[str] = Field(default=None, sa_type=Text())

    def __repr__(self):
        return f"<Algorithm(name={self.name}, tag={self.algorithm_tag})>"