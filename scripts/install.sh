#!/bin/sh
# kr-security-guide 스킬을 AI 도구들의 개인 스킬 폴더에 심볼릭 링크로 설치한다.
# 원본은 이 저장소 한 곳에 있으므로, 핸드북을 고치고 split.py를 돌리면 모든 도구에 바로 반영된다.
#
# 사용법:
#   sh scripts/install.sh                 # 설치된 도구(~/.claude, ~/.codex, ~/.gemini가 있는 것)에만 설치
#   sh scripts/install.sh claude codex    # 지정한 도구에만 설치 (폴더가 없으면 만듦)
#   sh scripts/install.sh --dry-run       # 실제로 바꾸지 않고 할 일만 출력
#   sh scripts/install.sh --uninstall     # 이 저장소를 가리키는 링크만 제거
set -eu

NAME="kr-security-guide"
SRC="$(cd "$(dirname "$0")/.." && pwd)/skills/$NAME"
DRY=0
UNINSTALL=0
TOOLS=""

for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY=1 ;;
    --uninstall) UNINSTALL=1 ;;
    claude|codex|gemini) TOOLS="$TOOLS $arg" ;;
    -h|--help) sed -n '2,10p' "$0"; exit 0 ;;
    *) echo "알 수 없는 인자: $arg (claude, codex, gemini, --dry-run, --uninstall)"; exit 2 ;;
  esac
done

[ -f "$SRC/SKILL.md" ] || { echo "스킬을 찾을 수 없습니다: $SRC"; exit 1; }

base_dir() {
  case "$1" in
    claude) echo "$HOME/.claude" ;;
    codex) echo "$HOME/.codex" ;;
    gemini) echo "$HOME/.gemini" ;;
  esac
}

EXPLICIT=1
if [ -z "$TOOLS" ]; then
  EXPLICIT=0
  TOOLS="claude codex gemini"
fi

run() {
  if [ "$DRY" -eq 1 ]; then echo "  (dry-run) $*"; else "$@"; fi
}

for tool in $TOOLS; do
  base="$(base_dir "$tool")"
  dest="$base/skills/$NAME"
  if [ ! -d "$base" ] && [ "$EXPLICIT" -eq 0 ]; then
    echo "- $tool: $base 없음 → 건너뜀"
    continue
  fi
  if [ "$UNINSTALL" -eq 1 ]; then
    if [ -L "$dest" ] && [ "$(readlink "$dest")" = "$SRC" ]; then
      run rm "$dest"; echo "- $tool: 제거$([ "$DRY" -eq 1 ] && echo ' 예정' || echo '함') ($dest)"
    else
      echo "- $tool: 이 저장소의 링크가 없음 → 건너뜀"
    fi
    continue
  fi
  if [ -L "$dest" ] && [ "$(readlink "$dest")" = "$SRC" ]; then
    echo "- $tool: 이미 설치됨 ($dest)"
    continue
  fi
  if [ -e "$dest" ] || [ -L "$dest" ]; then
    echo "- $tool: $dest 에 다른 파일이 있어 덮어쓰지 않음. 확인 후 직접 지우고 다시 실행하세요."
    continue
  fi
  run mkdir -p "$base/skills"
  run ln -s "$SRC" "$dest"
  if [ "$DRY" -eq 1 ]; then echo "- $tool: 설치 예정 ($dest → $SRC)"; else echo "- $tool: 설치함 ($dest → $SRC)"; fi
done
