from flask import Flask, render_template, request, jsonify
import sqlite3
import os

app = Flask(__name__)
DB = os.path.join(os.path.dirname(__file__), "support.db")

def get_db():
    return sqlite3.connect(DB)

def setup_db():
    conn = get_db()
    c = conn.cursor()

    c.execute("""CREATE TABLE IF NOT EXISTS complaints(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, email TEXT, message TEXT,
        status TEXT DEFAULT 'Pending'
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS orders(
        order_id TEXT PRIMARY KEY,
        customer TEXT, product TEXT, status TEXT
    )""")

    c.executemany(
        "INSERT OR IGNORE INTO orders VALUES(?,?,?,?)",
        [
            ("ORD101", "Rahul", "Laptop", "Shipped"),
            ("ORD102", "Priya", "Headphones", "Delivered"),
            ("ORD103", "Aman", "Keyboard", "Processing")
        ]
    )

    conn.commit()
    conn.close()

setup_db()

@app.route("/")
def home():
    conn = get_db()
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM orders")
    orders = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM complaints")
    complaints = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM complaints WHERE status='Pending'")
    pending = c.fetchone()[0]
    conn.close()

    return render_template(
        "index.html",
        orders=orders,
        complaints=complaints,
        pending=pending
    )

@app.route("/chat", methods=["POST"])
def chat():
    message = request.json.get("message", "").lower()

    if any(x in message for x in ["hello", "hi", "hey"]):
        reply = "Hello! Welcome to SupportSphere. How can I help you?"
    elif "order" in message or "track" in message:
        reply = "Please enter your Order ID in the Order Tracking section."
    elif "refund" in message:
        reply = "Please register a complaint. Our support team can assist you."
    elif "complaint" in message:
        reply = "You can submit your complaint using our Complaint Form."
    elif "thank" in message:
        reply = "You're welcome! Happy to help."
    else:
        reply = "Thank you for contacting SupportSphere. Please describe your issue or register a complaint."

    return jsonify({"reply": reply})

@app.route("/track/<order_id>")
def track(order_id):
    conn = get_db()
    c = conn.cursor()
    c.execute("SELECT * FROM orders WHERE order_id=?", (order_id.upper(),))
    order = c.fetchone()
    conn.close()

    if not order:
        return jsonify({"error": "Order not found. Please check your Order ID."}), 404

    return jsonify({
        "order_id": order[0],
        "customer": order[1],
        "product": order[2],
        "status": order[3]
    })

@app.route("/complaint", methods=["POST"])
def complaint():
    data = request.get_json(silent=True) or {}
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    message = data.get("message", "").strip()

    if not all([name, email, message]):
        return jsonify({"message": "Please fill all fields."}), 400

    conn = get_db()
    c = conn.cursor()
    c.execute(
        "INSERT INTO complaints(name,email,message) VALUES(?,?,?)",
        (name, email, message)
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Complaint submitted successfully!"})

@app.route("/admin")
def admin():
    conn = get_db()
    c = conn.cursor()
    c.execute("SELECT * FROM complaints ORDER BY id DESC")
    complaints = c.fetchall()
    conn.close()
    return render_template("admin.html", complaints=complaints)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
