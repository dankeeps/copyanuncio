#!/usr/bin/env bash
# Instala (ou atualiza) a skill /copyanuncio no Claude Code desta máquina.
# A sua pasta "Copy Anúncio" não é tocada.
set -euo pipefail
ORIGEM="$(cd "$(dirname "$0")" && pwd)/skill"
DESTINO="$HOME/.claude/skills/copyanuncio"
VENV="$HOME/.config/copyanuncio/venv"

mkdir -p "$HOME/.claude/skills" "$HOME/.config/copyanuncio"
rm -rf "$DESTINO"
cp -R "$ORIGEM" "$DESTINO"
echo "Skill instalada em $DESTINO"

if ! command -v ffmpeg >/dev/null; then
  if command -v brew >/dev/null; then
    echo "Instalando o ffmpeg..."; brew install ffmpeg
  else
    echo "ATENÇÃO: falta o ffmpeg (https://ffmpeg.org/download.html)."
  fi
fi

if [ ! -x "$VENV/bin/python" ]; then
  echo "Preparando o Whisper (só na primeira vez)..."
  python3 -m venv "$VENV"
fi
"$VENV/bin/pip" install -q --upgrade pip >/dev/null
"$VENV/bin/pip" install -q faster-whisper
echo
echo "Pronto. Abra o Claude Code e digite /copyanuncio"
