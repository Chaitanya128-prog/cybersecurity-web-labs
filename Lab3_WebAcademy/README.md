# Lab 3 — IDOR / Broken Access Control

Web Academy-style local training lab.

## Run on Kali/Ubuntu

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 app.py
```

Open:
```text
http://127.0.0.1:5000
```

## One-click start

```bash
chmod +x START_LAB.sh STOP_LAB.sh
./START_LAB.sh
```

## One-click stop

```bash
./STOP_LAB.sh
```

## Training account

```text
alice / Alice2025!
```

## Files

- `app.py` — intentionally vulnerable application
- `LAB3.md` — learner guide
- `SOLUTION.md` — instructor solution
- `templates/` — UI
- `static/` — styling

## Safety

Local educational target only. Do not expose the vulnerable service to the public internet.
