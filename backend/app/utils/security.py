from datetime import datetime, timedelta
from jose import jwt, JWTError
from passlib.context import CryptContext
from app.config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES
from app.models import User
# JWT 的头部和载荷都是base64url 编码头部包含算法和类型，
# 载荷包含用户信息以及token截止时间,签名由头部载荷和密钥经过算法计算而成，然后将头部载荷签名组成token
# 后端接收到token，用密钥算出签名，和token自带的签名做对比，一致代表内容没被修改，不一致：拒绝


# 密码哈希上下文
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    """密码加密：明文转哈希值"""
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """密码校验：对比明文和哈希值"""
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(user_id: int) -> str:
    """生成JWT令牌，把用户id放进token里"""
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode = {"sub": str(user_id), "exp": expire} #playload
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(token: str) -> User | None:
    """解析token，获取对应用户"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM]) #内部自动签名校验、过期校验，校验不成功就走except
        print(f"[DEBUG] jwt解析payload={payload}")
        user_id = payload.get("sub")#用密钥和token算出载荷（用户ID和截止时间），校验成功才能继续这一步
        print(f"[DEBUG] payload sub={repr(user_id)}, type={type(user_id)}")
        if user_id is None:
            return None
    except JWTError as e: #校验异常
        print(f"[DEBUG] JWT解析异常：{e}")
        return None
    
    user = await User.get_or_none(id=int(user_id)) #user_id不为空，但可能数据库没有这个用户
    print(f"[DEBUG] 查询数据库 user={user}")
    return user

# 1、user_id为空：return none
# user_id不为空：但是可能数据库后来删除了这个用户 return none
# 2、签名错误 return none
# 3、过期    return none

'''我大概懂了，重新整理一下逻辑：先注册，数据库存储用户名，哈希后的密码信息（这里可能由用户名已被注册的错误）。
再登录，登录也要去数据库验证数据是否对得上（对不上密码或者用户名返回错误信息），对上了就返回一段token，这个token由三部分组成（header/payload/signiture）,
签名由header+payload+密钥由算法计算而得，下次访问其他需要登录验证的接口就会校验这段token，检验的方法是用同样的方法算出签名与携带的token中的签名对比，
对比一致就认证成功，（这里可能出现，token过期需重新登录）。通常情况下，密钥是不会被反向推演出，'''