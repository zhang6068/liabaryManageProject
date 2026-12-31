from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from app.models import User
from app.utils.security import get_current_user

# 从请求头 Authorization: Bearer xxx 中提取token
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/user/login", auto_error=False)

async def login_required(token: str = Depends(oauth2_scheme)) -> User:
    """登录校验依赖：接口加了这个就必须传有效token才能访问"""
    print(f"[DEBUG] 接收到的原始token = {repr(token)}")
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="未登录，请先登录",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user = await get_current_user(token)  #这个函数可能返回none/User,none对应很多错误原因：user_id不存在，校验失败等
    if not user: #
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="登录已过期，请重新登录", #返回模糊提示
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return user
