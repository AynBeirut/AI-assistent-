#!/usr/bin/env bash
# Simple deployment/update script for AynBeirut AI Agent on Hetzner
# Usage (on server): sudo -u aynbeirut bash scripts/deploy.sh
set -euo pipefail
APP_DIR="/opt/aynbeirut"
VENV_DIR="$APP_DIR/.venv"
SERVICE_NAME="aynbeirut"

if [[ ! -d "$APP_DIR" ]]; then
  echo "App directory $APP_DIR not found" >&2
  exit 1
fi

cd "$APP_DIR"

echo "[1/5] Pulling latest code..."
git fetch --all --quiet || true
git reset --hard origin/main || true

echo "[2/5] Activating venv..."
source "$VENV_DIR/bin/activate"

if [[ -f requirements.txt ]]; then
  echo "[3/5] Installing/updating Python dependencies..."
  pip install --upgrade pip --quiet
  pip install -r requirements.txt
else
  echo "requirements.txt missing, skipping dependency install" >&2
fi

echo "[4/5] Reloading systemd service..."
systemctl restart "$SERVICE_NAME"
sleep 2
systemctl is-active --quiet "$SERVICE_NAME" && echo "Service active" || (echo "Service failed" >&2; journalctl -u "$SERVICE_NAME" -n 40 --no-pager; exit 1)

echo "[5/5] Done. Recent logs:"; journalctl -u "$SERVICE_NAME" -n 20 --no-pager
