# 数据库连接配置
from tortoise.contrib.fastapi import RegisterTortoise
from fastapi import FastAPI
from app.config import DB_URL,TORTOISE_MODEL
from contextlib import asynccontextmanager

@asynccontextmanager
async def db_init(app:FastAPI,):
    async with RegisterTortoise(
        app,
        db_url=DB_URL,
        modules={"models":TORTOISE_MODEL},
        generate_schemas=True,
        add_exception_handlers=True
    ):
        yield