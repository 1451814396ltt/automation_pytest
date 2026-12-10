"""环境配置：优先读环境变量，方便 CI 中切换测试环境。"""
import os

# 默认用 httpbin.org 作为可运行的示例接口；真实项目改成自己的服务地址
# BASE_URL = os.getenv("API_BASE_URL", "https://httpbin.org").rstrip("/")
BASE_URL = os.getenv("API_BASE_URL", "http://192.168.1.101:8020").rstrip("/")
TIMEOUT = float(os.getenv("API_TIMEOUT", "10"))

DEFAULT_HEADERS = {
    "User-Agent": "api-test-framework/1.0",
    "Accept": "application/json",
}
