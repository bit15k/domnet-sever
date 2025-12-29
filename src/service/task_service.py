import time
import random
import uuid
from sqlalchemy.orm import Session
from src.model import CalculationTask, TaskStatus

class TaskService:
    @staticmethod
    def generate_queue_number():
        """生成排队序号：日期时间(毫秒) + 3位随机数"""
        timestamp = int(time.time() * 1000)
        rand_val = random.randint(100, 999)
        return f"{timestamp}{rand_val}"

    async def create_new_task(self, db: Session, user_id: int, algorithm_id: str, file_paths: list):
        import json
        
        new_task = CalculationTask(
            id=str(uuid.uuid4()),
            algorithm_id=algorithm_id,
            user_id=user_id,
            file_paths_json=json.dumps(file_paths),
            status=TaskStatus.WAITING,
            queue_number=self.generate_queue_number()
        )
        
        db.add(new_task)
        db.commit()
        db.refresh(new_task)
        return new_task