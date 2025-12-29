import asyncio
from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware

from .database import init_db
from .router import user
# 导入你的调度器单例
from .service.task_scheduler import scheduler

# 定义生命周期逻辑
@asynccontextmanager
async def lifespan(app: FastAPI):
    # 【启动阶段】
    print("正在初始化数据库...")
    init_db() 
    
    # 启动后台 R 脚本排队 Worker
    # asyncio.create_task 会在后台运行协程，不会阻塞 lifespan 的完成
    worker_task = asyncio.create_task(scheduler.run_worker())
    print("后台 R 脚本调度器已启动...")
    
    yield  # 分割线
    
    # 【关闭阶段】
    print("正在停止后台调度器...")
    worker_task.cancel() # 停止 Worker 协程
    try:
        await worker_task
    except asyncio.CancelledError:
        print("调度器已安全关闭")
    print("正在关闭应用...")

# 将 lifespan 传入 FastAPI 实例
app = FastAPI(lifespan=lifespan)

# CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(user.router)
# 建议之后在这里注册 analysis 路由
# app.include_router(analysis.router)

@app.get("/")
async def root():
    return {"message": "DOMNET-SERVER 后端服务已启动"}