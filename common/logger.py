"""简单日志：同时输出到控制台和 reports/test.log。"""
import logging
from pathlib import Path

LOG_DIR = Path(__file__).resolve().parents[1] / "reports"
if not LOG_DIR.exists():
    LOG_DIR.mkdir(parents=True, exist_ok=True)

logger = logging.getLogger("api_test")
logger.setLevel(logging.INFO)

if not logger.handlers:
    fmt = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")

    console = logging.StreamHandler()
    console.setFormatter(fmt)
    logger.addHandler(console)

    file_handler = logging.FileHandler(LOG_DIR / "test.log", encoding="utf-8")
    file_handler.setFormatter(fmt)
    logger.addHandler(file_handler)
