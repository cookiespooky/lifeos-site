#!/usr/bin/env bash
# Копирует базу знаний Life OS из кода Life OS: она пишется там (site/src/docs/ и site/scripts/docs.py), здесь — копия,
# чтобы GitHub собирал сайт без доступа к коду. Ничего не коммитит: что изменилось — `git status src/docs`.
#   scripts/sync-docs.sh                  — из ../projects/lifeos или из LIFEOS_CODE
set -Eeuo pipefail
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CODE="${LIFEOS_CODE:-$ROOT_DIR/../projects/lifeos}"
[[ -d "$CODE/site/src/docs" && -f "$CODE/site/scripts/docs.py" ]] || { echo "нет базы знаний в $CODE/site/src/docs" >&2; exit 1; }
rm -rf "$ROOT_DIR/src/docs"
cp -R "$CODE/site/src/docs" "$ROOT_DIR/src/docs"
cp "$CODE/site/scripts/docs.py" "$ROOT_DIR/scripts/docs.py"
echo "база знаний: $(find "$ROOT_DIR/src/docs" -name '*.md' | wc -l | tr -d ' ') страниц из $CODE/site/src/docs"
