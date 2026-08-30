from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)
DB = "lab2.db"
FLAG = "FLAG{sqli_query_manipulation}"

def init_db():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS products")
    cur.execute(
        "CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT, category TEXT, price TEXT, secret TEXT)"
    )
    cur.executemany(
        "INSERT INTO products VALUES (?, ?, ?, ?, ?)",
        [
            (1, "Wireless Mouse", "Accessories", "$18", "Public product"),
            (2, "USB-C Hub", "Accessories", "$29", "Public product"),
            (3, "Laptop Stand", "Office", "$35", "Public product"),
            (4, "Internal Security Token", "Internal", "$0", FLAG),
        ],
    )
    conn.commit()
    conn.close()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/search")
def search():
    q = request.args.get("q", "")
    results = []
    error = None

    # INTENTIONALLY VULNERABLE for the local training lab.
    # No query means no database search, so the flag is NOT visible on page load.
    if q:
        query = (
            "SELECT id, name, category, price, secret "
            "FROM products WHERE name LIKE '%" + q + "%'"
        )
        try:
            conn = sqlite3.connect(DB)
            results = conn.execute(query).fetchall()
            conn.close()
        except sqlite3.Error as e:
            error = f"Database error: {e}"

    return render_template(
        "search.html",
        q=q,
        results=results,
        error=error,
    )

if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=False)
