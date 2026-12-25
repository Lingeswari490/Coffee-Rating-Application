
from flask import Flask, render_template, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "coffee.db"


# Connect to database
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create coffee table and add items
def init_db():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            votes INTEGER DEFAULT 0
        )
    """)

    count = conn.execute("SELECT COUNT(*) FROM items").fetchone()[0]

    if count == 0:
        coffees = [
            ("Cappuccino",),
            ("Latte",),
            ("Espresso",),
            ("Mocha",),
            ("Americano",),
            ("Cold Coffee",)
        ]

        conn.executemany(
            "INSERT INTO items (name) VALUES (?)",
            coffees
        )

    conn.commit()
    conn.close()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Get all coffee items
@app.route("/items", methods=["GET"])
def get_items():
    conn = get_db()

    items = conn.execute(
        "SELECT * FROM items ORDER BY votes DESC, id ASC"
    ).fetchall()

    conn.close()

    return jsonify([dict(item) for item in items])


# Vote for a coffee
@app.route("/items/<int:item_id>/vote", methods=["POST"])
def vote(item_id):
    conn = get_db()

    cursor = conn.execute(
        "UPDATE items SET votes = votes + 1 WHERE id = ?",
        (item_id,)
    )

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "Coffee item not found"}), 404

    item = conn.execute(
        "SELECT * FROM items WHERE id = ?",
        (item_id,)
    ).fetchone()

    conn.commit()
    conn.close()

    return jsonify(dict(item))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
