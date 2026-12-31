# 校验参数模型
from pydantic import BaseModel,Field
from typing import Any

class BookBase(BaseModel):
    title:str=Field(min_length=1,max_length=50,description="书名，1-50个字符")
    author:str=Field(min_length=1,max_length=50,description="作者，1-50个字符")
    price:float=Field(ge=0,description="价格，必须大于等于0")
    category:str=Field(min_length=2,max_length=10,description="类别，2-10个字符")

class BookCreate(BookBase):
    '''新增图书请求模型'''
    pass

class BookUpdate(BookBase):
    '''编辑更新图书请求模型'''
    id:int=Field(ge=1,description="图书ID，必须为正整数")

# 图书查询参数模型
class BookQuery(BaseModel):
    keyword:str=""
    category:str=""
    page:int=Field(default=1,ge=1) #默认为1，最小为1
    page_size:int=Field(default=5,ge=1,le=100)



class CateCreate(BaseModel):
    category:str=Field(min_length=2,max_length=10,description="类别名称")
    des:str=Field(max_length=20,description="类别详情")
    sum:int=Field(ge=0,description="类别书目总量")
    status:bool=Field(default=True,description="状态默认为启用，true：启用，false：禁用")

class CateUpdate(CateCreate):
    id:int=Field(ge=1)
    

# 统一响应模型 + 工具函数
class ApiResponse(BaseModel):
    code:int
    message:str
    data:Any|None=None

def success(data=None,message:str="操作成功"):
    return ApiResponse(
        code=200,
        data=data,
        message=message)

def error(code:int=500,message:str="操作失败",data=None):

    return ApiResponse(
        code=code,
        message=message,
        data=data
    )


# 用户相关模型
class UserCreate(BaseModel):
    '''注册请求'''
    username:str=Field(min_length=3,max_length=20,description="用户名3-20位")
    password:str=Field(min_length=6,max_length=20,description="密码6-20位")

class UserLogin(BaseModel):
    '''登录请求'''
    username:str
    password:str

class TokenInfo(BaseModel):
    '''登录返回token'''
    access_token:str
    token_type:str="bearer"