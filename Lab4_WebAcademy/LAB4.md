# Lab 4 — Stored XSS

## Scenario
An internal announcement board lets employees post comments. A privileged administrator later reviews the same stored comments.

## Training account
`alice / Alice2025!`

## Objective
Identify and demonstrate a stored cross-site scripting vulnerability using a harmless proof of concept.

## Workflow
1. Login as Alice.
2. Post a normal comment.
3. Capture `POST /comment` with Burp.
4. Inspect the `body` parameter.
5. Test whether HTML is encoded or interpreted.
6. Use a harmless local PoC such as a script that changes the document title.
7. Revisit the board and observe execution.
8. Understand why execution in a privileged review context increases impact.
9. Document root cause and remediation.

## Root cause
The comment is rendered with Jinja's `safe` filter, disabling normal HTML escaping.

## Remediation
Use contextual output encoding; do not mark untrusted data safe. If rich HTML is required, sanitize it with a strict allowlist. Use CSP as defense-in-depth.

## Flag
`FLAG{stored_xss_admin_review}`

Local educational target only.
