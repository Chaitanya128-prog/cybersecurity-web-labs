# Lab 1 — Instructor Solution

> Keep this file separate from the learner-facing walkthrough.

## 1. Identify the enumeration issue

Open `/login` and submit an obviously invalid username with an incorrect password.

Then submit a likely existing username with an incorrect password.

The application intentionally responds differently:

- Unknown username → `Account not found.`
- Existing username + wrong password → `Account found, but the password is incorrect.`

That difference allows username enumeration.

## 2. Capture the request

With Burp Suite Proxy enabled, submit the form and inspect the request:

```http
POST /login
Content-Type: application/x-www-form-urlencoded

username=...
password=...
```

Send it to Repeater to compare responses.

## 3. Confirm the account

Use the observed response difference to identify the privileged username.

For this lab, the intended privileged username is:

```text
admin
```

## 4. Controlled password test

Use:

```text
wordlists/lab-passwords.txt
```

against the local lab only.

The intended weak password is:

```text
Winter2025!
```

## 5. Authenticate

Log in with:

```text
Username: admin
Password: Winter2025!
```

The administrator dashboard displays:

```text
FLAG{auth_enumeration_and_weak_passwords}
```

## 6. What the learner should conclude

The issue is not simply "the password was guessable."

There are two related authentication weaknesses:

1. Account existence is disclosed through different error messages.
2. A privileged account uses a weak/predictable password.

Together, these reduce the effort required to compromise a privileged account.

## 7. Recommended fixes

Use one generic message such as:

> Invalid username or password.

Also implement:

- Strong unique passwords
- MFA for privileged accounts
- Rate limiting / adaptive throttling
- Authentication monitoring
- Secure password hashing
- Removal of default credentials
- Appropriate alerting for repeated failures
