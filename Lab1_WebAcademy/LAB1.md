# Lab 1 — Authentication Investigation

## Theme

**Username Enumeration + Weak Credentials**

## Scenario

You are performing a basic security assessment of an internal employee portal. The security team suspects that the login system leaks account information and that privileged credentials may be weak.

## Objective

1. Inspect the authentication workflow.
2. Determine whether usernames can be enumerated.
3. Use the provided small lab wordlist to investigate weak credentials.
4. Authenticate as the administrator.
5. Capture the flag.
6. Explain the root causes and recommend fixes.

## Suggested learning path

### Stage 1 — Observe

Open the login page and submit clearly different usernames with an incorrect password.

Compare the responses.

Question:

> Does the application give the same message for an unknown username and a known username with a wrong password?

### Stage 2 — Confirm enumeration

Use Burp Suite Proxy or Repeater to make the requests easier to compare.

Record the response differences.

The key learning point is that **authentication error behavior can leak account existence**.

### Stage 3 — Controlled credential testing

Use only the included `wordlists/lab-passwords.txt` against this local lab.

The goal is to learn how a small, controlled credential test works—not to perform an unrestricted password attack.

### Stage 4 — Authenticate

After discovering the administrator's weak credential, log in normally and reach the administrator dashboard.

### Stage 5 — Explain

Answer:

- What information was leaked?
- Why did the login response allow enumeration?
- Why is a weak privileged password dangerous?
- What controls would prevent or reduce these issues?

## Evidence to capture

- Login page
- Request to `/login`
- Different responses for unknown vs existing username
- Controlled credential test
- Successful administrator login
- Flag
- Remediation notes

## Root causes

This lab intentionally contains two weaknesses:

1. **Username enumeration:** the server returns different messages depending on whether the username exists.
2. **Weak privileged credential:** the administrator password is intentionally included in a small training wordlist.

## Remediation

A real application should:

- Return a generic authentication failure message.
- Avoid revealing whether an account exists.
- Rate-limit repeated authentication failures.
- Monitor suspicious login activity.
- Require strong, unique passwords.
- Protect privileged accounts with MFA.
- Store passwords using a modern password-hashing algorithm such as Argon2id, scrypt, or bcrypt.
- Avoid default credentials.

## Flag

`FLAG{auth_enumeration_and_weak_passwords}`

## Safety

This application is intentionally vulnerable. Run it locally or inside an isolated training network. Never expose the vulnerable service to the public internet.
