# Cybersecurity Beginner Lab 1

## Authentication Investigation

A deliberately vulnerable Flask lab teaching:

- Authentication workflow inspection
- Username enumeration
- Controlled credential testing
- Weak privileged credentials
- Basic Burp Suite methodology
- Security remediation

## Run on Kali/Ubuntu without Docker

Requirements:

- Python 3
- pip
- A browser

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

## One-click start on Linux

```bash
chmod +x START_LAB.sh
./START_LAB.sh
```

## One-click stop

```bash
./STOP_LAB.sh
```

## Files

- `app.py` — intentionally vulnerable application
- `LAB1.md` — learner guide
- `SOLUTION.md` — instructor solution
- `wordlists/lab-passwords.txt` — small lab-only wordlist
- `templates/` — UI
- `static/` — styling

## Safety

This application is intentionally vulnerable. Use only on localhost or an isolated training network. Do not expose it to the public internet.
