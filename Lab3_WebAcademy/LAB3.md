# Lab 3 — IDOR / Broken Access Control

## Academy-style challenge

### Scenario
You are an authenticated employee testing an internal portal. The UI only exposes resources belonging to your account. The application also exposes object identifiers in URLs and API endpoints.

Your task is to determine whether the backend performs an authorization check every time an object is requested.

### Training account
`alice / Alice2025!`

### Objectives
- Identify object references.
- Distinguish authentication from authorization.
- Use Burp Proxy/Repeater to compare requests.
- Demonstrate object-level authorization failure.
- Access one administrator-owned object and capture the flag.
- Document the root cause and remediation.

### Suggested path
1. Log in as Alice.
2. Inspect the dashboard.
3. Open your profile and note `/profile/alice`.
4. Capture a profile request and test another username.
5. Inspect your order JSON endpoint, e.g. `/api/orders/ORD-1042`.
6. Change only the object identifier and compare the JSON response.
7. Inspect invoice identifiers and test whether the server enforces ownership.
8. Find an administrator-owned object and verify unauthorized access.
9. Capture the flag.
10. Write the finding.

### What to compare
For each test, record:
- Request method and path
- Object identifier
- HTTP status
- Response body
- Whether the returned object belongs to the authenticated user

### Key concept
**Authentication:** establishes the identity of the current user.

**Authorization:** decides whether that identity is allowed to access the requested object.

An IDOR is commonly described as a direct object reference combined with missing or ineffective authorization checks.

### Root cause in this lab
The vulnerable endpoints trust identifiers such as `/invoice/<invoice_id>` and `/api/orders/<order_id>` without verifying that the requested object's owner matches the authenticated user or an authorized role.

### Remediation
- Perform server-side authorization on every object access.
- Do not rely on hidden links or client-side restrictions.
- Centralize access-control policy.
- Return `403 Forbidden` for authenticated users who are not authorized.
- Log suspicious cross-account object access.
- Use least privilege.

### Flag
`FLAG{idor_object_level_authorization}`

### Safety
This is an intentionally vulnerable localhost training application. Do not expose it to the public internet.
