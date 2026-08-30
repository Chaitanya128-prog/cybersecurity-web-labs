# Lab 4 — Instructor Solution

Login:
`alice / Alice2025!`

Normal request:
```http
POST /comment HTTP/1.1
Host: 127.0.0.1:5000
Content-Type: application/x-www-form-urlencoded

body=Hello
```

Harmless PoC:
```html
<script>document.title='XSS-DEMO'</script>
```

The application stores the body and later renders it using:
```jinja2
{{c[2]|safe}}
```
Therefore the browser interprets the stored content as HTML/JavaScript.

A privileged review page exists at:
```text
/admin/review
```
The lab includes a local administrator session for demonstrating why stored XSS can become more serious when privileged users review attacker-controlled content.

Flag:
`FLAG{stored_xss_admin_review}`

Secure rendering:
```jinja2
{{ c[2] }}
```
Do not use `|safe` for untrusted user input.
