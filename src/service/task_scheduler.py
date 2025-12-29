import asyncio
import subprocess
import os
from datetime import datetime
from sqlmodel import Session, select
from src.database import engine
from src.model.task_model import CalculationTask, TaskStatus
# 如果有算法映射逻辑，导入算法模型
from src.model.algorithm_model import Algorithm

class TaskScheduler:
    def __init__(self):
        # 创建一个异步队列
        self.queue = asyncio.Queue()
        # 记录当前运行的任务ID
        self.current_task_id = None

    async def add_task_to_queue(self, task_id: str):
        """将任务ID放入队列"""
        await self.queue.put(task_id)

    async def run_worker(self):
        """后台常驻进程：循环消费队列中的任务"""
        print("--- R 脚本排队调度器已启动 ---")
        while True:
            # 获取任务ID（如果队列为空则在此异步等待）
            task_id = await self.queue.get()
            self.current_task_id = task_id
            
            try:
                await self._process_task(task_id)
            except Exception as e:
                print(f"调度器处理任务 {task_id} 出错: {str(e)}")
            finally:
                self.current_task_id = None
                self.queue.task_done()

    async def _process_task(self, task_id: str):
        """执行具体的 R 脚本逻辑并更新数据库状态"""
        # 使用 Session(engine) 替代旧的 SessionLocal()
        with Session(engine) as db:
            try:
                # 1. 查询任务并更新状态为：计算中
                # 注意：SQLModel 推荐使用 db.exec(select(...))
                statement = select(CalculationTask).where(CalculationTask.id == task_id)
                task = db.exec(statement).first()
                
                if not task:
                    print(f"任务 {task_id} 未找到，跳过。")
                    return

                task.status = TaskStatus.COMPUTING
                task.start_time = datetime.now()
                db.add(task)
                db.commit()
                db.refresh(task)

                # 2. 准备执行参数 (根据 algorithm_id 匹配不同的脚本)
                # 这里可以根据您之前定义的 algorithm_tag 分发参数
                # 示例：假设逻辑封装在了一个私有方法中
                script_path, r_params = self._prepare_r_arguments(task, db)
                
                if not script_path:
                    raise Exception(f"未找到对应的 R 脚本配置，算法ID: {task.algorithm_id}")

                # 3. 异步调用 Rscript
                print(f"进程启动：正在处理任务 {task_id} (算法: {task.algorithm_id})...")
                process = await asyncio.create_subprocess_exec(
                    "Rscript", script_path, *r_params,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE
                )

                stdout, stderr = await process.communicate()

                # 4. 更新结束状态
                if process.returncode == 0 and "SUCCESS" in stdout.decode():
                    task.status = TaskStatus.COMPLETED
                    print(f"任务 {task_id} 计算成功。")
                else:
                    error_msg = stderr.decode()
                    print(f"R 脚本错误输出: {error_msg}")
                    task.status = TaskStatus.WAITING # 实际建议改为 FAILED 状态
                
                task.end_time = datetime.now()
                db.add(task)
                db.commit()

            except Exception as e:
                db.rollback()
                print(f"任务 {task_id} 执行期间发生异常: {str(e)}")
            finally:
                # with 语句会自动关闭 session
                pass

    def _prepare_r_arguments(self, task: CalculationTask, db: Session):
        """
        根据任务信息准备 R 脚本路径和参数列表。
        这里可以根据 task.algorithm_id 去 Algorithm 表查询 tag。
        """
        # 查询算法标识
        algo_statement = select(Algorithm).where(Algorithm.id == task.algorithm_id)
        algo = db.exec(algo_statement).first()
        
        if not algo:
            return None, []

        # 这里的参数解包逻辑需要根据您 file_paths_json 的结构来处理
        # 简单演示：
        import json
        params = json.loads(task.file_paths_json) # 假设存的是 list
        
        # 脚本文件名对应 tag
        script_name = f"{algo.algorithm_tag}.R"
        script_path = os.path.join(os.getcwd(), "src", "rscript", script_name)
        
        return script_path, params

# 实例化全局单例调度器
scheduler = TaskScheduler()