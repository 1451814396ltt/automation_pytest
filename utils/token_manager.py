"""token 管理：同一账号进程内只登录一次，缓存复用；失效时可用 clear() 强制重新登录。"""
from api.base_api import ApiClient
from api.login_api import login
from config.env import config

_cache: dict = {}


def get_token(username: str, password: str) -> str:
    """获取指定账号的 access_token，命中缓存则不再调登录接口。"""
    if username not in _cache:
        client = ApiClient(config["base_url"], config["timeout"], config["headers"])
        try:
            _cache[username] = login(client, username, password)
        finally:
            client.close()
    return _cache[username]


def clear(username: str = None) -> None:
    """清除缓存。不传账号名则全部清除（token 失效时调用，下次获取会重新登录）。"""
    if username is None:
        _cache.clear()
    else:
        _cache.pop(username, None)
