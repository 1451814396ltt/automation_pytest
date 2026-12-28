"""登录相关用例：只写场景和断言，接口封装在 api/，数据在 data/。"""
import pytest

from api.login_api import sign_in
from conftest import load_data
from utils.assert_util import assert_status_code, assert_json_contains


@pytest.mark.parametrize("case", load_data("login_data.yaml"), ids=lambda c: c["name"])
def test_login(api_client, case):
    """登录接口：按 data/login_data.yaml 的数据逐组校验。"""
    resp = sign_in(api_client, case["username"], case["password"])
    assert_status_code(resp, case.get("expect_status", 200))
    assert_json_contains(resp, {"code": case.get("expect_code", 200)})
