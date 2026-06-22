#!/usr/bin/env bash
# 从 ai-llm-workshop 根目录起静态服务，使 ../ppt/reference-assets 可访问。
# 用法：./serve-local.sh [port]
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PORT="${1:-8765}"
cd "$ROOT"
echo "Serving: $ROOT"
echo "Open:    http://127.0.0.1:${PORT}/timeline-deck/prototype-dial-v2.html"
exec python3 -m http.server "$PORT"
