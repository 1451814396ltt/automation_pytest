"""读取 config.yaml，按环境变量 TEST_ENV 切换环境。

用法：
    ./run_tests.sh                  # 使用 config.yaml 里 default 指定的环境
    TEST_ENV=dev ./run_tests.sh     # 强制使用 dev 环境

其他地方统一这样拿配置：
    from config.env import config
    config["base_url"]
"""
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CONFIG_FILE = ROOT / "config" / "config.yaml"


def load_config() -> dict:
    """加载指定环境的配置。环境名优先取环境变量 TEST_ENV，其次取 yaml 里的 default。"""
    with CONFIG_FILE.open(encoding="utf-8") as f:
        all_envs = yaml.safe_load(f)

    env = os.getenv("TEST_ENV", all_envs.get("default", "dev"))
    if env not in all_envs:
        raise ValueError(f"config.yaml 中不存在环境 [{env}]，可选: {[k for k in all_envs if k != 'default']}")

    cfg = all_envs[env]
    _apply_password_overrides(cfg)
    return cfg


def _apply_password_overrides(cfg: dict) -> None:
    """数据库密码统一从环境变量读取，不落在配置文件里（安全约定）。"""
    db = cfg.setdefault("db", {})
    overrides = {
        "mysql": "MYSQL_PASSWORD",
        "postgresql": "PG_PASSWORD",
        "mongo": "MONGO_PASSWORD",
        "redis": "REDIS_PASSWORD",
    }
    for section, env_name in overrides.items():
        value = os.getenv(env_name)
        if value and section in db:
            db[section]["password"] = value


# 模块级单例：整个进程只加载一次配置
config = load_config()
