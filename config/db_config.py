"""数据库配置：优先读环境变量，别把密码写进代码。"""
import os

MYSQL = dict(host=os.getenv("MYSQL_HOST", "127.0.0.1"),
             port=int(os.getenv("MYSQL_PORT", "3306")),
             user=os.getenv("MYSQL_USER", "root"),
             password=os.getenv("MYSQL_PASSWORD", ""),
             database=os.getenv("MYSQL_DB", "atp_pro_db"), charset="utf8mb4")

PG = dict(host=os.getenv("PG_HOST", "192.168.1.101"),
          port=int(os.getenv("PG_PORT", "5432")),
          user=os.getenv("PG_USER", "postgres.unizysoft"),
          password=os.getenv("PG_PASSWORD", "28e5e7500f2efd74f9e41bd55eedc8c4"),
          dbname=os.getenv("PG_DB", "postgres"))

MONGO_URI = os.getenv("MONGO_URI", "mongodb://127.0.0.1:27017")
MONGO_DB = os.getenv("MONGO_DB", "test")

REDIS = dict(host=os.getenv("REDIS_HOST", "127.0.0.1"),
             port=int(os.getenv("REDIS_PORT", "6379")),
             db=int(os.getenv("REDIS_DB", 0)),
             password=os.getenv("REDIS_PASSWORD") or None,
             decode_responses=True)