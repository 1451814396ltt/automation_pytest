"""数据库薄封装：统一 query / execute / close，用例不必关心底层驱动。"""
import pymysql, psycopg2
from pymongo import MongoClient
import redis as redis_lib
from config.db_config import MYSQL, PG, MONGO_URI, MONGO_DB, REDIS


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
    return SQLClient(pymysql.connect(**MYSQL))

def pg_client():
    return SQLClient(psycopg2.connect(**PG))


class MongoWrapper:
    def __init__(self):
        self.client = MongoClient(MONGO_URI)
        self.db = self.client[MONGO_DB]
    def query(self, collection, filt=None):
        return list(self.db[collection].find(filt or {}, {"_id": 0}))
    def execute(self, collection, op, *args):      # op="insert_one"/"delete_many" 等
        return getattr(self.db[collection], op)(*args)
    def close(self): self.client.close()


class RedisWrapper:
    def __init__(self):
        self.client = redis_lib.Redis(**REDIS)

    def query(self, key):
        return self.client.get(key)

    def execute(self, op, *args):
        return getattr(self.client, op)(*args)

    def close(self):
        self.client.close()