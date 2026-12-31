
# 数据库模型
from tortoise.models import Model
from tortoise import fields

class Book(Model):
    id=fields.IntegerField(pk=True)
    title=fields.CharField(max_length=20,description="书名")
    author=fields.CharField(max_length=30,description="作者")
    price=fields.DecimalField(max_digits=5,decimal_places=2,description="价格")
    category=fields.CharField(min_length=2,max_length=10,description="类别名称，最大字符数位10")

    
    
    

class Category(Model):
    id=fields.IntField(pk=True)
    category=fields.CharField(max_length=20,unique=True,description="类别名称")

    des=fields.CharField(max_length=200,description="类别详情")
    sum=fields.IntField(description="类别数目")
    status=fields.BooleanField(default=True,description="状态,true为启用，false为禁用")

# 用户模型
class User(Model):
    id=fields.IntField(pk=True)
    username=fields.CharField(max_length=20,unique=True,description="用户名，唯一")
    hashed_password=fields.CharField(max_length=128,description="哈希后的密码")
    created_at=fields.DatetimeField(auto_now_add=True,description="创建时间")