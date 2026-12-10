from sys import path
import pytest
from cases.conftest import load_yaml
from utils.assertions import assert_status_code, assert_json_contains


def test_department_statistics():
    """
    部门数统计
    :return:
    """
    resp = api_client.get("/api/v1/system/operation/supplier.rfq.op.query/execute")

# def test_get_user(api_client):
#     resp = api_client.get("/api/v1/system/operation/supplier.rfq.op.query/execute")       # ① 换成你的接口路径
#     assert_status_code(resp, 200)              # ② 换成你期望的状态码
#     assert_json_contains(resp, {"code": 0})    # ③ 换成你期望返回里的字段和值


# def test_create_user(api_client):
#     payload = {"page":1,"size":20,"dsl":{"order":[{"field":"deadline_at","direction":"asc"}],"where":{"op":"in","field":"status","value":["draft","sent","closed"]},"select":["id","code","title","department.name","deadline_at","effective_status","target_supplier_count","quoted_supplier_count"]}}
#     resp = api_client.post("/api/v1/system/operation/supplier.rfq.op.query/execute", json=payload) # ② 发出去
#     assert_status_code(resp, 200)                     # ③ 检查状态码
#     assert_json_contains(resp, {"code": 200})           # ④ 检查返回内容


# 多组用例
# @pytest.mark.parametrize("case", load_yaml("my_post_cases.yaml"), ids=lambda c: c["name"])
# def test_create_user(api_client, case):
#     resp = api_client.post("/api/user", json=case["payload"])
#     assert_status_code(resp, 200)
#     assert_json_contains(resp, case["expect"])

