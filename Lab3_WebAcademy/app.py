from flask import Flask, render_template, request, redirect, url_for, session, jsonify, abort

app = Flask(__name__)
app.secret_key = "lab3-webacademy-training-secret"

# Intentionally vulnerable local training data.
USERS = {
    "alice": {
        "username": "alice",
        "password": "Alice2025!",
        "name": "Alice Johnson",
        "email": "alice@corp.local",
        "role": "Employee",
        "department": "Sales"
    },
    "bob": {
        "username": "bob",
        "password": "Bob2025!",
        "name": "Bob Singh",
        "email": "bob@corp.local",
        "role": "Employee",
        "department": "Finance"
    },
    "admin": {
        "username": "admin",
        "password": "Admin2025!",
        "name": "System Administrator",
        "email": "admin@corp.local",
        "role": "Administrator",
        "department": "IT"
    }
}

# Object IDs intentionally look realistic rather than simply matching user IDs.
ORDERS = {
    "ORD-1042": {"owner": "alice", "product": "Security Awareness Training", "status": "Completed", "total": "$240"},
    "ORD-1043": {"owner": "alice", "product": "Laptop Dock", "status": "Processing", "total": "$129"},
    "ORD-2088": {"owner": "bob", "product": "Finance Software License", "status": "Completed", "total": "$480"},
    "ORD-9001": {"owner": "admin", "product": "Privileged Access Hardware", "status": "Confidential", "total": "$4,800"},
}

INVOICES = {
    "INV-1042": {"owner": "alice", "title": "Training Invoice", "amount": "$240", "status": "Paid", "notes": "Standard employee training"},
    "INV-2088": {"owner": "bob", "title": "Finance License", "amount": "$480", "status": "Paid", "notes": "Finance department license"},
    "INV-9001": {
        "owner": "admin",
        "title": "Privileged Infrastructure Invoice",
        "amount": "$4,800",
        "status": "Confidential",
        "notes": "Restricted administrator infrastructure purchase",
        "secret": "FLAG{idor_object_level_authorization}"
    },
}

MESSAGES = {
    "MSG-101": {"owner": "alice", "subject": "Welcome", "body": "Welcome to the employee portal."},
    "MSG-202": {"owner": "bob", "subject": "Finance Notice", "body": "Quarterly finance review scheduled."},
    "MSG-900": {"owner": "admin", "subject": "Security Team", "body": "Restricted security operations message.", "secret": "FLAG{idor_object_level_authorization}"},
}

def current_user():
    key = session.get("username")
    return USERS.get(key)

def require_login():
    if not current_user():
        return redirect(url_for("login"))
    return None

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip().lower()
        password = request.form.get("password", "")
        user = USERS.get(username)
        if user and user["password"] == password:
            session["username"] = username
            return redirect(url_for("dashboard"))
        error = "Invalid username or password."
    return render_template("login.html", error=error)

@app.route("/dashboard")
def dashboard():
    guard = require_login()
    if guard: return guard
    user = current_user()
    own_orders = [dict(id=k, **v) for k, v in ORDERS.items() if v["owner"] == user["username"]]
    own_invoices = [dict(id=k, **v) for k, v in INVOICES.items() if v["owner"] == user["username"]]
    return render_template("dashboard.html", user=user, orders=own_orders, invoices=own_invoices)

@app.route("/profile/<username>")
def profile(username):
    guard = require_login()
    if guard: return guard
    user = USERS.get(username)
    if not user:
        abort(404)
    # INTENTIONALLY VULNERABLE: no authorization check for the requested object.
    return render_template("profile.html", profile=user, viewer=current_user())

@app.route("/api/orders/<order_id>")
def api_order(order_id):
    guard = require_login()
    if guard: return jsonify(error="authentication required"), 401
    order = ORDERS.get(order_id)
    if not order:
        return jsonify(error="order not found"), 404
    # INTENTIONALLY VULNERABLE: object-level authorization is missing.
    return jsonify(id=order_id, **order)

@app.route("/invoice/<invoice_id>")
def invoice(invoice_id):
    guard = require_login()
    if guard: return guard
    invoice = INVOICES.get(invoice_id)
    if not invoice:
        abort(404)
    # INTENTIONALLY VULNERABLE: object-level authorization is missing.
    return render_template("invoice.html", invoice=invoice, invoice_id=invoice_id, viewer=current_user())

@app.route("/api/messages/<message_id>")
def api_message(message_id):
    guard = require_login()
    if guard: return jsonify(error="authentication required"), 401
    message = MESSAGES.get(message_id)
    if not message:
        return jsonify(error="message not found"), 404
    # INTENTIONALLY VULNERABLE: object-level authorization is missing.
    return jsonify(id=message_id, **message)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
