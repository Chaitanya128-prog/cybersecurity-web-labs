# Lab 2 — Instructor Solution

1. Open `http://127.0.0.1:5000/search`.
2. Search for `mouse`.
3. Notice the URL contains `q=mouse`.
4. Capture the GET request and send it to Burp Repeater.
5. A lab-only boolean-style payload is:

```text
' OR '1'='1' --
```

URL-encoded:

```text
%27%20OR%20%271%27%3D%271%27%20--
```

6. Send it and inspect the expanded result set.
7. The hidden internal record reveals:

```text
FLAG{sqli_query_manipulation}
```

Root cause: user input is concatenated into SQL.

Secure pattern:

```python
query = "SELECT id,name,category,price,secret FROM products WHERE name LIKE ?"
cur.execute(query, (f"%{q}%",))
```

The key learning outcome is that the flag should not be visible during normal page loading; it appears only after the intended database-query manipulation.
