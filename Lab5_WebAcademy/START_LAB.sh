#!/bin/bash
set -e
cd "$(dirname "$0")"
[ -d venv ] || python3 -m venv venv
source venv/bin/activate
pip install -q -r requirements.txt
command -v xdg-open >/dev/null 2>&1 && (sleep 2; xdg-open http://127.0.0.1:5000 >/dev/null 2>&1) &
python3 app.py
