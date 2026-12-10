"""requests 会话封装：统一 URL 拼接、超时、日志和鉴权。"""
from typing import Any, Dict, Optional
from urllib.parse import urljoin

import requests

from common.logger import logger


class ApiClient:
    def __init__(self, base_url: str, timeout: float = 10,
                 default_headers: Optional[Dict[str, str]] = None):
        self.base_url = base_url.rstrip("/") + "/"
        self.timeout = timeout
        self.session = requests.Session()
        if default_headers:
            self.session.headers.update(default_headers)

    def request(self, method: str, url: str, **kwargs: Any) -> requests.Response:
        full_url = url if url.startswith(("http://", "https://")) else urljoin(self.base_url, url.lstrip("/"))
        kwargs.setdefault("timeout", self.timeout)

        logger.info(">>> %s %s | params=%s json=%s", method.upper(), full_url,
                    kwargs.get("params"), kwargs.get("json"))
        resp = self.session.request(method.upper(), full_url, **kwargs)
        logger.info("<<< status=%s | body=%s", resp.status_code, resp.text[:500])
        return resp

    def get(self, url: str, **kwargs: Any) -> requests.Response:
        return self.request("GET", url, **kwargs)

    def post(self, url: str, **kwargs: Any) -> requests.Response:
        return self.request("POST", url, **kwargs)

    def put(self, url: str, **kwargs: Any) -> requests.Response:
        return self.request("PUT", url, **kwargs)

    def delete(self, url: str, **kwargs: Any) -> requests.Response:
        return self.request("DELETE", url, **kwargs)

    def set_token(self, token: str, prefix: str = "Bearer") -> None:
        """登录后调用，后续请求自动带 Authorization。"""
        self.session.headers.update({"Authorization": f"{prefix} {token}"})

    def close(self) -> None:
        self.session.close()
