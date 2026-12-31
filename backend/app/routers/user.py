from fastapi import APIRouter, Depends
from app.models import User
from app.schemas import UserCreate, UserLogin, TokenInfo, success, error
from app.utils.security import hash_password, verify_password, create_access_token
from app.dependencies import login_required

user_route = APIRouter(prefix="/user", tags=["用户管理"])

# 注册接口（公开）
@user_route.post("/register")
async def register(user: UserCreate):
    # 校验用户名是否已存在
    exist_user = await User.get_or_none(username=user.username)
    if exist_user:
        return error(code=400, message="用户名已被注册")
    
    # 密码哈希后存入数据库
    hashed_pwd = hash_password(user.password)
    new_user = await User.create(
        username=user.username,
        hashed_password=hashed_pwd
    )
    return success(message="注册成功", data={"id": new_user.id, "username": new_user.username})

# 登录接口（公开）
@user_route.post("/login")
async def login(user: UserLogin):
    # 查找用户
    db_user = await User.get_or_none(username=user.username)
    if not db_user:
        return error(code=400, message="用户名或密码错误")
    
    # 校验密码
    if not verify_password(user.password, db_user.hashed_password):
        return error(code=400, message="用户名或密码错误")
    
    # 生成token
    token = create_access_token(db_user.id)
    return success(data=TokenInfo(access_token=token))

# 获取当前用户信息（需要登录）
@user_route.get("/me")
async def get_me(current_user: User = Depends(login_required)):
    return success(data={
        "id": current_user.id,
        "username": current_user.username
    })
