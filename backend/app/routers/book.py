# 路由
from fastapi import APIRouter,Body,Depends
from app.models import Book,Category,User
from app.schemas import BookCreate,BookUpdate,success,error,BookQuery,CateUpdate,CateCreate
from app.dependencies import login_required
from typing import List,Annotated,Dict
from math import ceil
from pydantic import Field
book_route=APIRouter(prefix="/book",tags=["图书管理"])

# 查询
@book_route.get("/query1")
async def query_book(query:BookQuery=Depends(),current_user:User=Depends(login_required)):
    # 1. 构建基础查询集（全量图书）
    query_set= Book.all().order_by("id")

    # 2. 动态追加筛选条件：书名模糊搜索
    if query.keyword.strip():
        query_set= query_set.filter(title__contains=query.keyword.strip())
    
    # 3. 动态追加筛选条件：分类精确匹配
    if query.category.strip():
        query_set= query_set.filter(category=query.category.strip())

    # 4. 统计符合条件的总条数（给前端计算总页数用）
    count=await query_set.count()

    # 5. 分页取数：计算偏移量 + 限制每页条数(基于前面查询的条件结果)
    
    offset=(query.page-1)*query.page_size
    pagetotal=max(ceil(count/query.page_size),1)
    book_list=await query_set.offset(offset).limit(query.page_size).values()

    page_data= {
        "total":count,
        "totalpage":pagetotal,
        "currentpage":query.page,
        "pagesize":query.page_size,
        "data":book_list
    }
    return success(data=page_data)



# 新建
@book_route.post("/create")
async def create_book(book:BookCreate,current_user:User=Depends(login_required)):
    b1=await Book.create(**book.model_dump())
    exist = await Category.get_or_none(category=book.category)
    if not exist:
        raise ValueError("该分类不存在！")
    await Category.filter(id=exist.id).update(sum=Category.sum + 1)
    return success(message=f"添加书籍成功,ID为:{b1.id}!")
    

# 编辑
@book_route.put("/edit")
async def edit_book(book:BookUpdate,current_user:User=Depends(login_required)):
    b1 = await Book.get(id=book.id)
    for key, value in book.model_dump(exclude_none=True).items():
        setattr(b1, key, value)
    await b1.save()
    return success(message=f"ID为{book.id}书籍信息修改成功")

# 删除
@book_route.delete("/del/{id}")
async def delete(id:int,current_user:User=Depends(login_required)):
    b1=await Book.get(id=id)
    await b1.delete()
    return success(message=f"ID为{id}书籍删除成功！") 


# 获取类别
@book_route.get("/get_category")
async def get_category():
    data=await Category.all().order_by("id").values() #**.values()**查询集（QuerySet）的方法,变量是数据库查询对象，返回字典
    return success(data=data)


# 添加类别
# @book_route.post("/add_cate")
# async def add_category(cate:Annotated[List[Annotated[str,Field(min_length=2,max_length=10)]],Body(...),Field(description="类别列表")]):
#     for item in cate:
#         exist=await Category.filter(category=item)
#         if exist:
#             return error(code=400, message=f"分类「{item}」已存在")
        
#     clist = [Category(category=item) for item in cate]
#     await Category.bulk_create(clist)
#     return success(message="类别添加成功")

@book_route.post("/add_cate")
async def add_cate(
    cate: Annotated[
        list[CateCreate],
        Body(description="类别管理字段"),
        Field(min_length=1)
    ]
):
    # 本次提交内部去重校验
    cate_names = [item.category for item in cate]
    if len(cate_names) != len(set(cate_names)):
        return error(code=400, message="本次提交内存在重复分类名称")

    for item in cate:
        exists = await Category.filter(category=item.category).exists()
        exists1=await Book.filter(category=item.category).count()
        print(exists1)
        if exists:
            return error(code=400, message=f"分类「{item.category}」已存在")

        if exists1>0:
            item.sum=exists1

    
    clist = [
        Category(
            category=item.category,
            des=item.des,
            sum=item.sum,
            status=item.status
        )
        for item in cate
    ]
    await Category.bulk_create(clist)
    return success(message="类别添加成功")

    
# 删除类别 
@book_route.delete("/del_cate/{id}")
async def del_cate(id:int):
    c1=await Category.get(id=id)
    # 校验：是否有图书正在使用该分类
    sum=await Book.filter(category=c1.category).count()
    if sum>0:
        return error(code=400,message=f"该类别下有{sum}本图书，无法删除")
    await c1.delete()
    return success(message=f"类别:{c1.category}删除成功")
    

# 编辑类别
@book_route.put("/edit_cate")
async def edit_cate(cate:CateUpdate):
    exist=await Category.get_or_none(category=cate.category)
    if exist and exist.id!=cate.id:
        return error(code=400,message="该类别已存在")
    await Category.get(id=cate.id).update(**cate.model_dump(exclude={'id'}))
    # 同步更新所有该分类图书的分类字段
    await Book.filter(category=exist.category).update(category=cate.category)
    return success(message="类别修改成功")