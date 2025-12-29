from typing import Optional
from datetime import datetime
import enum
from sqlmodel import SQLModel, Field, Column, Enum, Text

# 状态枚举定义保持不变
class TaskStatus(str, enum.Enum):
    WAITING = "等待中"
    COMPUTING = "计算中"
    COMPLETED = "已经完成"
    DESTROYING = "等待销毁中"

class ResultFileStatus(str, enum.Enum):
    DESTROYED = "销毁"
    EXISTING = "存在"

class CalculationTask(SQLModel, table=True):
    __tablename__ = "calculation_tasks"

    # id 唯一标识
    id: str = Field(primary_key=True, index=True, max_length=50)
    
    # 算法id (通常对应 Algorithm 表的 id)
    algorithm_id: str = Field(nullable=False, max_length=50)
    
    # 用户id
    user_id: int = Field(nullable=False)
    
    # 任务开始时间
    start_time: Optional[datetime] = Field(default=None)
    
    # 任务结束时间
    end_time: Optional[datetime] = Field(default=None)
    
    # 任务状态 (SQLModel 处理 Enum 的标准写法)
    status: TaskStatus = Field(
        sa_column=Column(Enum(TaskStatus), nullable=False, default=TaskStatus.WAITING)
    )
    
    # 算法所需的文件存储位置 (JSON)
    # 使用 sa_type=Text() 确保不会发生之前遇到的类型定义冲突报错
    file_paths_json: str = Field(sa_type=Text(), nullable=False)
    
    # 结果文件状态
    result_status: ResultFileStatus = Field(
        sa_column=Column(Enum(ResultFileStatus), nullable=False, default=ResultFileStatus.EXISTING)
    )
    
    # 排队序号
    queue_number: str = Field(unique=True, nullable=False, max_length=100)

    def __repr__(self):
        return f"<CalculationTask(id={self.id}, status={self.status}, queue_no={self.queue_number})>"