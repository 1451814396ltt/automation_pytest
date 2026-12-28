"""菜单模块接口封装：每个接口一个方法，用例不直接拼 URL。"""
from api.base_api import ApiClient

MENU_TREE = "/api/v1/system/operation/ui.menu.op.tree/execute"


def query_menu_tree(client: ApiClient, payload: dict = None):
    """查询菜单树。"""
    return client.post(MENU_TREE, json=payload or {})
