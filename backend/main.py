from fastapi import FastAPI,Request
from app.routers.book import book_route
from app.routers.user import user_route
from app.database import db_init

from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from tortoise.exceptions import DoesNotExist
from fastapi import HTTPException

# 数据库连接
app=FastAPI(lifespan=db_init)




# 1. 捕获参数校验错误（前端传参不符合Pydantic定义时触发）
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request:Request,exc:RequestValidationError):
    return JSONResponse(
        status_code=200, #HTTP状态码同意返回200，用业务code区分错误
        content={
            "code":400,
            "message":"参数格式错误，请检查输入",
            "data":None
        }
    )

# 2. 捕获数据不存在异常（Tortoise的get查询不到数据时自动抛出）
@app.exception_handler(DoesNotExist)
async def dose_not_exist(request:Request,exc:DoesNotExist):
    return JSONResponse(
        status_code=200,
        content={
            "code":404,
            "message":"数据不存在",
            "data":None
        }
    )

# 3. 兜底异常：捕获所有其他未处理的错误
@app.exception_handler(Exception)
async def global_exception_handlesr(resquest:Request,exc:Exception):
    # 实际项目中这里可以加日志，把错误详情记录下来，不返回给前端
    return JSONResponse(
        status_code=200,
        content={
            "code":500,
            "message":"服务器内部错误,请稍后重试",
            "data":None
        }
    )

# 捕获401未授权异常，转成统一格式
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=200,
        content={
            "code": exc.status_code,
            "message": exc.detail,
            "data": None
        }
    )

app.include_router(book_route)
app.include_router(user_route)
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app",host="127.0.0.1",port=8000,reload=True)
