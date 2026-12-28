"""登录接口封装。"""
from api.base_api import ApiClient

SIGN_IN = "/api/v1/system/auth/sign-in"


def sign_in(client: ApiClient, username: str, password: str):
    """发送登录请求，返回原始响应（供用例自定义断言，比如负向场景）。"""
    return client.post(SIGN_IN, json={"username": username, "password": password})


def login(client: ApiClient, username: str, password: str) -> str:
    """成功登录路径：校验响应并返回 access_token。"""
    resp = sign_in(client, username, password)
    assert resp.status_code == 200, f"登录 HTTP 异常: {resp.status_code}，响应: {resp.text}"
    body = resp.json()
    assert body.get("code") == 200, f"登录业务失败: {body}"
    return body["data"]["access_token"]
