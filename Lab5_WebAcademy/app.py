from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "lab5-csrf-training"
DB = "lab5.db"
FLAG = "FLAG{csrf_state_change}"

USERS = {
    "alice": {"password": "Alice2025!", "name": "Alice Johnson"},
    "admin": {"password": "Admin2025!", "name": "Security Administrator"}
}

def init_db():
    c = sqlite3.connect(DB)
    x = c.cursor()
    x.execute("DROP TABLE IF EXISTS profiles")
    x.execute("CREATE TABLE profiles(username TEXT PRIMARY KEY, email TEXT)")
    x.executemany("INSERT INTO profiles VALUES (?, ?)", [
        ("alice", "alice@corp.local"),
        ("admin", "admin@corp.local")
    ])
    c.commit()
    c.close()

def logged_in():
    return session.get("username")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        u = request.form.get("username", "").strip().lower()
        p = request.form.get("password", "")
        if u in USERS and USERS[u]["password"] == p:
            session["username"] = u
            return redirect("/account")
        error = "Invalid username or password."
    return render_template("login.html", error=error)

@app.route("/account")
def account():
    if not logged_in():
        return redirect("/login")
    c = sqlite3.connect(DB)
    email = c.execute(
        "SELECT email FROM profiles WHERE username=?", (logged_in(),)
    ).fetchone()[0]
    c.close()
    return render_template("account.html", username=logged_in(), email=email)

@app.route("/change-email", methods=["POST"])
def change_email():
    if not logged_in():
        return "Authentication required", 401

    new_email = request.form.get("email", "")
    if not new_email or len(new_email) > 120:
        return "Invalid email", 400

    # INTENTIONALLY VULNERABLE:
    # There is no CSRF token and no Origin/Referer validation.
    # The server relies only on the authenticated session cookie.
    c = sqlite3.connect(DB)
    c.execute(
        "UPDATE profiles SET email=? WHERE username=?",
        (new_email, logged_in())
    )
    c.commit()
    c.close()
    return redirect("/account")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=False)
