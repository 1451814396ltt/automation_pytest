"""部门模块接口封装。"""
from api.base_api import ApiClient

DEPARTMENT_QUERY = "/api/v1/system/operation/hr.department.op.query/execute"


def query_departments(client: ApiClient, payload: dict):
    """分页查询部门列表。"""
    return client.post(DEPARTMENT_QUERY, json=payload)
