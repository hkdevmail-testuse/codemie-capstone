#!/usr/bin/env bash
set -euo pipefail

APP_NAME="expense-tracker"
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SRC_DIR="$ROOT_DIR/src"
DIST_DIR="$ROOT_DIR/dist"

rm -rf "$DIST_DIR"
mkdir -p "$DIST_DIR"

# Create a deployable source bundle (suitable for Docker/VM/PaaS buildpacks)
(
  cd "$SRC_DIR"
  zip -r "$DIST_DIR/${APP_NAME}.zip" . \
    -x "__pycache__/*" "*.pyc" ".venv/*"
)

echo "Artifact created: $DIST_DIR/${APP_NAME}.zip"
