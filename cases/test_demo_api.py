"""可直接运行的示例用例（基于 httpbin.org）。"""
import pytest

from utils.assertions import assert_json_contains, assert_status_code
from cases.conftest import load_yaml

# pytestmark = pytest.mark.skip(reason="示例用例，基于 httpbin.org，暂不执行")


# @pytest.mark.smoke
# @pytest.mark.api
# def test_get_ok(api_client):
#     resp = api_client.get("/get", params={"q": "pytest"})
#     assert_status_code(resp)
#     assert_json_contains(resp, {"args": {"q": "abc"}})
#
#
# @pytest.mark.parametrize("case", load_yaml("post_cases.yaml"), ids=lambda c: c["name"])
# def test_post_echo(api_client, case):
#     resp = api_client.post("/post", json=case["payload"])
#     assert_status_code(resp)
#     assert_json_contains(resp, {"json": case["payload"]})
#
#
# @pytest.mark.api
# def test_404_status(api_client):
#     resp = api_client.get("/status/404")
#     assert_status_code(resp, 404)
#
#
# @pytest.mark.api
# def test_auth_header(api_client):
#     api_client.set_token("demo-token")
#     resp = api_client.get("/headers")
#     assert_status_code(resp)
#     assert resp.json()["headers"]["Authorization"] == "Bearer demo-token"
#     api_client.session.headers.pop("Authorization", None)
