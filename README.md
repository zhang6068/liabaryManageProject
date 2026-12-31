# 图书管理系统（Library Management System）

一个前后端分离的图书管理系统，支持用户注册登录、图书增删改查、分类管理。

## 功能特性

- **用户认证**：注册 / 登录，密码使用 bcrypt 哈希存储，登录后颁发 JWT Token（有效期 24 小时）
- **图书管理**：书名关键字模糊搜索、按分类筛选、分页查询，以及新增、编辑、删除
- **分类管理**：批量新增分类、编辑分类（同步更新关联图书）、删除分类（有关联图书时禁止删除）
- **权限控制**：前端路由守卫 + 后端登录校验依赖，未登录自动跳转登录页
- **统一响应格式**：所有接口返回 `{ code, message, data }` 结构，用业务 code 区分成功与错误

## 技术栈

| 层 | 技术 |
| --- | --- |
| 前端 | Vue 3（`<script setup>`）、Vue Router 4、Vite 8 |
| 后端 | Python 3.12、FastAPI、Tortoise ORM、Uvicorn |
| 数据库 | MySQL（aiomysql 驱动，启动时自动建表） |
| 认证 | JWT（python-jose，HS256）+ passlib（bcrypt） |
| 包管理 | 后端 uv / 前端 npm |

## 项目结构

```
liabaryManageProject/
├── backend/                        # FastAPI 后端
│   ├── app/
│   │   ├── routers/
│   │   │   ├── book.py             # 图书 / 分类路由
│   │   │   └── user.py             # 注册 / 登录 / 用户信息路由
│   │   ├── utils/security.py       # JWT 生成解析、密码哈希
│   │   ├── config.py               # 数据库连接、JWT 密钥配置
│   │   ├── database.py             # Tortoise ORM 初始化（自动建表）
│   │   ├── dependencies.py         # 登录校验依赖（Bearer Token）
│   │   ├── models.py               # Book / Category / User 数据模型
│   │   └── schemas.py              # Pydantic 请求/响应模型、统一响应函数
│   ├── main.py                     # 应用入口（含全局异常处理）
│   ├── pyproject.toml              # uv 依赖清单
│   └── uv.lock                     # 依赖锁定文件
└── frontend/                       # Vue 3 前端
    ├── src/
    │   ├── views/                  # Login / BookManage / Category 页面
    │   ├── layouts/MainLayout.vue  # 主布局（导航 + 退出登录）
    │   ├── components/MyDialog.vue # 通用弹窗组件
    │   ├── router/index.js         # 路由配置 + 登录守卫
    │   └── utils/request.js        # fetch 封装（自动携带 Token）
    ├── index.html
    ├── package.json
    └── vite.config.js              # /api 代理到后端 8000 端口
```

## 环境要求

- Python **3.12**（后端，需安装 [uv](https://docs.astral.sh/uv/)）
- Node.js **^22.18.0 或 >=24.12.0**（前端）
- MySQL（本地服务）

## 快速开始

### 1. 准备数据库

本地 MySQL 中创建数据库（默认配置：库名 `db`，账号 `root`，密码 `123456`，可在 [backend/app/config.py](backend/app/config.py) 中修改）：

```sql
CREATE DATABASE db CHARACTER SET utf8mb4;
```

表结构无需手动创建，后端启动时 Tortoise ORM 会自动建表。

### 2. 启动后端

```bash
cd backend
uv sync                    # 安装依赖
uv run uvicorn main:app --reload
# 或直接: python main.py
```

服务地址：<http://127.0.0.1:8000>

### 3. 启动前端

```bash
cd frontend
npm install
npm run dev
```

浏览器打开 <http://localhost:5173>，Vite 会将 `/api` 开头的请求代理到后端 8000 端口。

### 4. 使用

- 首次使用请先**注册**账号（用户名至少 3 位，密码至少 6 位），再登录
- 先在「分类管理」中创建分类，再到「图书管理」中添加图书

## 配置说明

后端配置集中在 [backend/app/config.py](backend/app/config.py)：

| 配置项 | 说明 | 默认值 |
| --- | --- | --- |
| `DB_URL` | 数据库连接串 | `mysql://root:123456@localhost:3306/db` |
| `SECRET_KEY` | JWT 签名密钥 | 占位符，生产环境务必更换 |
| `ALGORITHM` | JWT 算法 | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token 有效期（分钟） | `60*24`（24 小时） |

## API 接口一览

> 前端统一通过 `/api` 前缀访问（Vite 代理会去掉该前缀），以下为后端实际路径。

| 方法 | 路径 | 说明 | 需要登录 |
| --- | --- | --- | --- |
| POST | `/user/register` | 用户注册 | ❌ |
| POST | `/user/login` | 登录，返回 `access_token` | ❌ |
| GET | `/user/me` | 获取当前用户信息 | ✅ |
| GET | `/book/query1` | 图书分页查询（`keyword`/`category`/`page`/`page_size`） | ✅ |
| POST | `/book/create` | 新增图书 | ✅ |
| PUT | `/book/edit` | 编辑图书 | ✅ |
| DELETE | `/book/del/{id}` | 删除图书 | ✅ |
| GET | `/book/get_category` | 获取分类列表 | ❌ |
| POST | `/book/add_cate` | 批量添加分类 | ❌ |
| PUT | `/book/edit_cate` | 编辑分类（同步更新关联图书） | ❌ |
| DELETE | `/book/del_cate/{id}` | 删除分类（有关联图书时拒绝） | ❌ |

### 统一响应格式

所有接口（含异常）都返回相同结构：

```json
{
  "code": 200,        // 200 成功；400 参数错误；401 未登录/Token 过期；404 数据不存在；500 服务器错误
  "message": "操作成功",
  "data": null
}
```

需要登录的接口在请求头携带 Token：`Authorization: Bearer <access_token>`

## 注意事项

- [backend/app/config.py](backend/app/config.py) 中的数据库密码和 JWT 密钥为本地开发默认值，部署到生产环境前务必修改
- 图书新增接口会校验分类是否存在，不存在则报错，请先创建分类

## 后续规划（Roadmap）

以下功能尚未实现，可作为后续迭代方向：

| 功能 | 说明 |
| --- | --- |
| 借阅管理 | 借书 / 还书 / 续借流程，借阅记录查询，超期提醒与罚款规则 |
| 库存管理 | 图书增加库存数量字段，借出自动扣减、归还自动恢复 |
| 角色权限 | 区分管理员与普通读者：读者可查询和借阅图书，管理员可管理图书、分类与用户 |
| 封面与图片上传 | 图书封面、分类图片的上传与展示 |
| 数据统计 | 仪表盘：藏书总量、分类分布、热门图书借阅排行 |
| 操作日志 | 记录关键操作（增删改、登录等），便于追踪与审计 |
| 生产部署 | Docker 容器化部署，配置迁移到环境变量（.env），启用 CORS 白名单 |
