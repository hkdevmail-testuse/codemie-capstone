#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VENV_DIR="$ROOT_DIR/.venv"

python3 -m venv "$VENV_DIR"
"$VENV_DIR/bin/pip" install --upgrade pip
"$VENV_DIR/bin/pip" install -r "$ROOT_DIR/src/requirements.txt"

# Import check ensures app module loads and Flask dependency resolves
PYTHONPATH="$ROOT_DIR/src" "$VENV_DIR/bin/python" -c "import app; import flask; print('OK')"
