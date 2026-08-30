from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "lab1-training-secret"

# Intentionally vulnerable training data.
# This is NOT a real credential store.
USERS = {
    "admin": {
        "password": "Winter2025!",
        "role": "Administrator",
        "email": "admin@corp.local"
    },
    "analyst": {
        "password": "Analyst2025!",
        "role": "Security Analyst",
        "email": "analyst@corp.local"
    }
}

FLAG = "FLAG{auth_enumeration_and_weak_passwords}"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    message = None
    message_type = "error"

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        # INTENTIONAL VULNERABILITY #1:
        # Different responses reveal whether a username exists.
        if username not in USERS:
            message = "Account not found."
        elif password != USERS[username]["password"]:
            message = "Account found, but the password is incorrect."
        else:
            session["username"] = username
            return redirect(url_for("dashboard"))

    return render_template("login.html", message=message, message_type=message_type)

@app.route("/dashboard")
def dashboard():
    username = session.get("username")
    if not username:
        return redirect(url_for("login"))

    user = USERS[username]
    is_admin = user["role"] == "Administrator"

    return render_template(
        "dashboard.html",
        username=username,
        user=user,
        is_admin=is_admin,
        flag=FLAG if is_admin else None
    )

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
