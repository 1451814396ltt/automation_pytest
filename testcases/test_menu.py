"""菜单权限相关用例。"""
import pytest

from api.menu_api import query_menu_tree
from conftest import load_data
from utils.assert_util import assert_status_code, assert_json_contains


# 让函数能够重复执行多条数据，每组数据算一条独立的用例，数据在 data/menu_permission.yaml
@pytest.mark.parametrize("case", load_data("menu_permission.yaml"), ids=lambda c: c["name"])
def test_menu_permission_verification(logged_in_client, case):
    """模块权限校验：不同角色看到的菜单不同。"""
    client = logged_in_client(case["username"], case["password"])
    resp = query_menu_tree(client)
    assert_status_code(resp, 200)
    assert_json_contains(resp, {"code": 200})
    actual = {mod["name"] for mod in resp.json()["data"]["result"]}
    expected = set(case["expected_menu"])
    assert actual == expected, (
        f"模块不一致，缺少: {expected - actual}，多出: {actual - expected}"
    )
