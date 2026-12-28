"""部门相关用例。"""
from api.department_api import query_departments
from conftest import load_data
from utils.assert_util import assert_status_code


def test_department_statistics(logged_in_client, pg_db, mysql_db):
    """部门数统计：接口返回的部门总数 == PostgreSQL hr_department 表记录数。"""
    case = load_data("department.yaml")
    client = logged_in_client(case["username"], case["password"])

    resp = query_departments(client, case["payload"])
    assert_status_code(resp, 200)
    api_count = resp.json()["data"]["result"]["total"]
    print("api_count: ", api_count)

    # 查数据库拿部门总数
    rows = pg_db.query(case["sql"]["postgresql"])   # postgresql
    db_count = rows[0]["cnt"]
    print("db_count: ", db_count)

    # MySQL 侧数据（暂只查询打印，不做比对）
    rows_msq = mysql_db.query(case["sql"]["mysql"])   # mysql
    print("rows_msq: ", rows_msq)

    assert api_count == db_count, (
        f"部门数量不一致：接口={api_count}，数据库={db_count}"
    )
