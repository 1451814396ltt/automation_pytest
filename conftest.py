"""全局 fixture：session 级登录、token 缓存、数据库连接、环境初始化。

import 机制说明：pytest 会自动发现根目录的 conftest.py，
其中 @pytest.fixture 的名字可以直接作为测试函数的参数使用；
load_data 是普通函数，测试文件里用 from conftest import load_data 导入。
"""
from pathlib import Path

import pytest
import yaml

from api.base_api import ApiClient
from utils.db_util import mysql_client, pg_client, MongoWrapper, RedisWrapper
from utils.token_manager import get_token
from config.env import config


@pytest.fixture(scope="session")
def logged_in_client():
    """登录工厂：用例调用时传账号密码，返回已注入 token 的 client（token 有缓存，同账号只登录一次）。"""
    clients = []

    def _login(username: str, password: str):
        client = ApiClient(config["base_url"], config["timeout"], config["headers"])
        clients.append(client)
        client.set_token(get_token(username, password))
        return client

    yield _login
    for client in clients:
        client.close()


@pytest.fixture(scope="session")
def api_client():
    """未登录的 API 客户端，适合登录接口本身或公开接口。"""
    client = ApiClient(config["base_url"], config["timeout"], config["headers"])
    yield client
    client.close()


@pytest.fixture(scope="session")
def mysql_db():
    db = mysql_client()
    yield db
    db.close()


@pytest.fixture(scope="session")
def pg_db():
    db = pg_client()
    yield db
    db.close()


@pytest.fixture(scope="session")
def mongo_db():
    db = MongoWrapper()
    yield db
    db.close()


@pytest.fixture(scope="session")
def redis_db():
    db = RedisWrapper()
    yield db
    db.close()


def load_data(name: str):
    """读取 data/ 目录下的 yaml 测试数据文件，返回解析后的内容。"""
    path = Path(__file__).resolve().parent / "data" / name
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f)
