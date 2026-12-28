"""数据库连接和查询封装：统一 query / execute / close，用例不必关心底层驱动。"""
import pymysql
import psycopg2
from pymongo import MongoClient
import redis as redis_lib

from config.env import config


class SQLClient:                       # MySQL 和 PG 共用，占位符都是 %s
    def __init__(self, conn): self.conn = conn

    def query(self, sql, params=None):
        with self.conn.cursor() as cur:
            cur.execute(sql, params or ())
            cols = [d[0] for d in cur.description]
            return [dict(zip(cols, row)) for row in cur.fetchall()]

    def execute(self, sql, params=None):
        with self.conn.cursor() as cur:
            cur.execute(sql, params or ())
        self.conn.commit()

    def close(self): self.conn.close()


def mysql_client():
    return SQLClient(pymysql.connect(**config["db"]["mysql"]))


def pg_client():
    return SQLClient(psycopg2.connect(**config["db"]["postgresql"]))


class MongoWrapper:
    def __init__(self):
        mongo = config["db"]["mongo"]
        self.client = MongoClient(mongo["uri"])
        self.db = self.client[mongo["database"]]

    def query(self, collection, filt=None):
        return list(self.db[collection].find(filt or {}, {"_id": 0}))

    def execute(self, collection, op, *args):      # op="insert_one"/"delete_many" 等
        return getattr(self.db[collection], op)(*args)

    def close(self): self.client.close()


class RedisWrapper:
    def __init__(self):
        redis_cfg = dict(config["db"]["redis"])
        redis_cfg["password"] = redis_cfg.get("password") or None
        self.client = redis_lib.Redis(**redis_cfg)

    def query(self, key):
        return self.client.get(key)

    def execute(self, op, *args):
        return getattr(self.client, op)(*args)

    def close(self):
        self.client.close()
