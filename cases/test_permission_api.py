import pytest
from utils.assertions import assert_status_code, assert_json_contains



SUPERADMIN_MENU = ['工作台', '供应商管理', '项目管理', '车辆管理', '待办事项', '组织人事', '设备管理', '消息中心', '考勤管理', '物料', '库存管理', '薪酬管理', '费用管理', '系统管理', '资料库', '总账', '固定资产', '财务报表', '凭证生成', '应收应付', '资金', '税务']
ADMIN_MENU = ['工作台', '供应商管理', '项目管理', '车辆管理', '待办事项', '组织人事', '设备管理', '消息中心', '考勤管理', '物料', '库存管理', '薪酬管理', '费用管理', '系统管理', '资料库']
EMPLOYEE_MENU = ['工作台', '待办事项', '消息中心', '资料库']


# 让函数能够重复执行多条数据，每组数据算一条独立的用例。参数名清单，这里需要传账号、密码、每一个权限需要对比的数据，id是给每一组数据起的名字
@pytest.mark.parametrize(
    "username, password, expected_menu",
    [
        pytest.param("admin", "admin", SUPERADMIN_MENU, id="super_admin"),
        pytest.param("A000006", "111111", ADMIN_MENU, id="basic_admin"),
        pytest.param("A000004", "111111", EMPLOYEE_MENU, id="employee"),

    ],
)
def test_menu_permission_verification(logged_in_client, username, password, expected_menu):
    """模块权限校验：不同角色看到的菜单不同。"""
    login_client = logged_in_client(username=username, password=password)
    resp = login_client.post("/api/v1/system/operation/ui.menu.op.tree/execute", json={})
    assert_status_code(resp, 200)
    assert_json_contains(resp, {"code": 200})
    actual = {mod["name"] for mod in resp.json()["data"]["result"]}
    expected = set(expected_menu)
    assert actual == expected, (
        f"模块不一致，缺少: {expected - actual}，多出: {actual - expected}"
    )

