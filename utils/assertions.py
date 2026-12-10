"""常用断言封装，减少用例里的重复代码。"""
import requests


def assert_status_code(resp: requests.Response, expected: int = 200) -> None:
    assert resp.status_code == expected, (
        f"期望状态码 {expected}，实际 {resp.status_code}，响应: {resp.text}"
    )


def assert_json_contains(resp: requests.Response, expected: dict) -> None:
    body = resp.json()
    for key, value in expected.items():
        assert key in body, f"响应中缺少字段 {key}，响应: {body}"
        assert body[key] == value, f"字段 {key} 期望 {value!r}，实际 {body[key]!r}"
