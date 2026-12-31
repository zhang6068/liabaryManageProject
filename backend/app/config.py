
# 数据库配置参数
DB_URL="mysql://root:123456@localhost:3306/db"
TORTOISE_MODEL=["app.models"]

# JWT配置

SECRET_KEY="your-secret-key-here-change-in-production" # 生产环境换成复杂随机字符串
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=60*24 #token有效期：24小时