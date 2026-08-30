# Lab 5 — CSRF / WebAcademy Style

## Scenario
An authenticated employee portal lets users change their email address. The application relies on a session cookie but does not implement an anti-CSRF token.

## Training account
`alice / Alice2025!`

## Objectives
- Understand CSRF.
- Identify a state-changing request.
- Inspect cookies and request parameters.
- Determine whether a CSRF token is present.
- Confirm the request in Burp Repeater.
- Build a harmless local proof-of-concept form.
- Explain why browser session credentials can make the attack possible.
- Document remediation.

## Suggested workflow
1. Login as Alice.
2. Change the email normally.
3. Capture `POST /change-email` with Burp.
4. Inspect the request body and headers.
5. Send it to Repeater and confirm the request succeeds with Alice's session.
6. Create a local attacker HTML page containing a form that submits to `/change-email`.
7. While Alice is authenticated, open the local attacker page.
8. Verify whether Alice's email changed.
9. Explain the role of the session cookie.
10. Document the missing CSRF control.

## Root cause
The state-changing endpoint validates authentication but has no CSRF token and no equivalent request-origin protection.

## Remediation
Use a strong unpredictable CSRF token bound to the user's session and validate it server-side. Use appropriate SameSite cookie settings and Origin/Referer checks as defense-in-depth.

## Flag
`FLAG{csrf_state_change}`

Local educational target only.
