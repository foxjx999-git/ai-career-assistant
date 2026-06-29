from fastapi import FastAPI
from contextlib import asynccontextmanager

import logging
from app.core.logger import setup_logging

from fastapi.middleware.cors import CORSMiddleware

from app.db.learning_repository import init_learning_records_table
from app.routers import health, learning

setup_logging()

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("AI 学习就业助手后端启动，开始初始化数据库表")
    init_learning_records_table()
    logger.info("数据库表初始化完成")
    yield
    logger.info("AI 学习就业助手后端关闭")

app = FastAPI(
    title="AI 学习就业助手",
    description="用于记录学习情况、评估技能缺口、推荐下一步任务的 AI 助手",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],

    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)

app.include_router(learning.router)


