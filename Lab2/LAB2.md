# Lab 2 — SQL Injection

## Scenario
A local product-search application uses a database query built from user input.

## Objective
Demonstrate that the `q` parameter can alter SQL logic and retrieve the hidden internal record.

## Learning path
1. Open Product Search.
2. Search for `mouse`.
3. Inspect the URL and identify `q`.
4. Capture the GET request in Burp and send it to Repeater.
5. Compare normal input with a harmless boolean-style test.
6. Use the intended SQL injection against this localhost lab.
7. Identify the hidden internal record and flag.
8. Explain the root cause and remediation.

## Key concept
The vulnerable application effectively builds:

```sql
SELECT ... FROM products
WHERE name LIKE '%USER_INPUT%'
```

The user input is concatenated into SQL instead of being treated strictly as data.

## Remediation
Use parameterized queries/prepared statements, avoid SQL string concatenation, and avoid returning raw database errors.

## Flag
`FLAG{sqli_query_manipulation}`

Use only against this local training target.
