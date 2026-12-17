#!/bin/zsh
set -euo pipefail
root="${0:A:h}"
for py in "${PLR_PYTHON:-}" "$root/.venv/bin/python3" "$root/../../.venv/bin/python3" python3 "$HOME/.pyenv/shims/python3" /opt/homebrew/bin/python3 /usr/local/bin/python3; do
    if [[ -n "$py" ]] && "$py" -c 'import sys,openpyxl; sys.exit(sys.version_info < (3, 10))' 2>/dev/null; then
        "$py" "$root/scripts/import_plr.py" --since 2026-12-12 "$@"
        if [[ -t 0 && $# -eq 0 ]]; then
            read -k 1 -s '?导入完成，按任意键关闭窗口。' || true
        fi
        exit 0
    fi
done
echo '请将 PLR_PYTHON 指向已安装 openpyxl 的 Python 3.10+ 解释器。' >&2
exit 1
