"""业务接口用例模板：配置 API_BASE_URL 后自动启用，未配置则跳过。"""
import os

import pytest

from utils.assertions import assert_status_code

# pytestmark = pytest.mark.skipif(
#     not os.getenv("API_BASE_URL"),
#     reason="未配置 API_BASE_URL，跳过业务接口用例",
# )
#
#
# @pytest.mark.smoke
# def test_login_example(api_client):
#     resp = api_client.post("/api/login", json={"username": "test", "password": "123456"})
#     assert_status_code(resp)
#     token = resp.json()["data"]["token"]
#     api_client.set_token(token)
#
#     profile = api_client.get("/api/user/profile")
#     assert_status_code(profile)
#     assert profile.json()["data"]["username"] == "test"
