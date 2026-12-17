#!/bin/zsh
# 默认输出到新临时目录，保留在 Word 或 Excel 内手工修改的成稿。
set -eu
cd "${0:A:h}"
export PYTHONDONTWRITEBYTECODE=1
RT="${CODEX_DEPENDENCIES:-$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies}"
export NODE_PATH="${NODE_PATH:-$RT/node/node_modules}"
export SOFFICE_BIN="${SOFFICE_BIN:-$RT/bin/override/soffice}"
NODE="${FCDI_NODE:-$RT/node/bin/node}"
PY="${FCDI_PYTHON:-/Library/Frameworks/Python.framework/Versions/3.14/bin/python3}"
[[ -x "$PY" ]] || PY=python3
[[ -x "$NODE" ]] || NODE=node
[[ -x "$SOFFICE_BIN" ]] || unset SOFFICE_BIN
export FCDI_CACHE="$(mktemp -d "${TMPDIR:-/tmp}/fcdi-rebuild.XXXXXXXX")"
print "本次复现目录  $FCDI_CACHE"
typeset -a indexargs publish
indexargs=(--saved-index)
publish=()
draw=0
for x in "$@";do
 case "$x" in
  --reindex) indexargs=() ;;
  --drawio) draw=1 ;;
  --publish) publish=(--publish) ;;
  *) print "可选参数为 --reindex、--drawio、--publish";exit 2 ;;
 esac
done
"$PY" 01_sources.py "${indexargs[@]}"
"$PY" 02_metadata.py --offline
"$PY" 03_evidence.py
"$PY" 04_audit.py
"$PY" 05_workbook.py
ln -s "$NODE_PATH" "$FCDI_CACHE/node_modules"
cp 06_book.mjs "$FCDI_CACHE/"
"$NODE" "$FCDI_CACHE/06_book.mjs"
"$PY" 07_excel_check.py
"$PY" "../../FCDI除氨论文/论文用图_20261216/重绘.py"
if (( draw ));then "$PY" 08_diagrams.py --from-yaml;fi
"$PY" 09_text.py
"$NODE" 10_thesis.cjs
"$PY" 11_render.py
"$PY" 12_check.py "${publish[@]}"
print "复现完成  $FCDI_CACHE"

