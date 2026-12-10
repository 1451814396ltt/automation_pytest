#!/usr/bin/env bash
# 一键运行 cases 下全部用例，并生成 HTML 报告
set -uo pipefail

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$PROJECT_DIR"

PYTHON="$PROJECT_DIR/.venv/bin/python"
REPORT="$PROJECT_DIR/reports/report.html"

if [[ ! -x "$PYTHON" ]]; then
    echo "找不到虚拟环境里的 Python: $PYTHON" >&2
    exit 1
fi

mkdir -p "$(dirname "$REPORT")"

"$PYTHON" -m pytest --html="$REPORT" --self-contained-html "$@"
status=$?

echo ""
echo "测试结束（退出码: $status）"
echo "报告已生成: $REPORT"
exit "$status"
