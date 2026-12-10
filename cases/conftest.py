"""pytest 公共夹具：整个测试会话共用一个 ApiClient（连接池复用）。"""
import yaml
import pytest
from common.http_client import ApiClient
from utils.assertions import assert_status_code
from config.config import BASE_URL, DEFAULT_HEADERS, TIMEOUT
from common.db_client import mysql_client, pg_client, MongoWrapper, RedisWrapper



@pytest.fixture(scope="session")
def logged_in_client():
    """登录工厂：用例调用时传账号密码，返回一个已登录的 client。"""
    clients = []

    def _login(username, password):
        client = ApiClient(BASE_URL, TIMEOUT, DEFAULT_HEADERS)
        clients.append(client)
        resp = client.post("/api/v1/system/auth/sign-in", json={
            "username": username,
            "password": password,
        })
        assert_status_code(resp, 200)
        body = resp.json()
        assert body["code"] == 200
        client.set_token(body["data"]["access_token"])
        return client

    yield _login
    for client in clients:
        client.close()


@pytest.fixture(scope="session")
def api_client():
    client = ApiClient(BASE_URL, TIMEOUT, DEFAULT_HEADERS)
    yield client
    client.close()


def load_yaml(name: str):
    from pathlib import Path

    path = Path(__file__).resolve().parents[1] / "testdata" / name
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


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

