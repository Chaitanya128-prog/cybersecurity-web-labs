#!/bin/bash
pkill -f "python3 app.py" 2>/dev/null || true
echo "Lab 2 stopped."
