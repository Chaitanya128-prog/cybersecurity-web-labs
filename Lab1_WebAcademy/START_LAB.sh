#!/bin/bash
set -e
cd "$(dirname "$0")"

if ! command -v python3 >/dev/null 2>&1; then
  echo "[ERROR] python3 is not installed."
  exit 1
fi

if [ ! -d "venv" ]; then
  echo "[1/3] Creating Python environment..."
  python3 -m venv venv
fi

source venv/bin/activate

echo "[2/3] Installing requirements..."
pip install -q -r requirements.txt

echo "[3/3] Starting Lab 1..."
if command -v xdg-open >/dev/null 2>&1; then
  (sleep 2; xdg-open http://127.0.0.1:5000 >/dev/null 2>&1) &
fi

python3 app.py
