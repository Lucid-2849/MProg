import sqlite3
from contextlib import closing

from flask import Flask, jsonify, request
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.json.ensure_ascii = False
DATABASE = "shop.db"


def query(sql, params=()):
    with closing(sqlite3.connect(DATABASE)) as connection:
        connection.row_factory = sqlite3.Row
        with connection:
            cursor = connection.execute(sql, params)
            rows = [dict(row) for row in cursor.fetchall()]
            return rows, cursor.lastrowid


def init_db():
    query("CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, password TEXT NOT NULL)")
    query(
        "CREATE TABLE IF NOT EXISTS items (id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "name TEXT NOT NULL, price REAL NOT NULL, color TEXT NOT NULL, quantity INTEGER NOT NULL)"
    )
    if not query("SELECT * FROM users")[0]:
        query("INSERT INTO users VALUES (?, ?)", ("admin", generate_password_hash("admin123")))
        for item in [("Notebook", 2.5, "blue", 100), ("Pen", 0.8, "black", 250), ("Backpack", 35.0, "green", 12)]:
            query("INSERT INTO items (name, price, color, quantity) VALUES (?, ?, ?, ?)", item)


@app.before_request
def check_auth():
    auth = request.authorization
    if auth and auth.type == "basic":
        rows, _ = query("SELECT password FROM users WHERE username = ?", (auth.username,))
        if rows and check_password_hash(rows[0]["password"], auth.password):
            return None
    return jsonify(error="Unauthorized"), 401, {"WWW-Authenticate": 'Basic realm="shop"'}


def is_valid(data):
    if not isinstance(data, dict):
        return False
    name, price, color, quantity = (data.get(key) for key in ("name", "price", "color", "quantity"))
    return (
        isinstance(name, str) and name.strip() != ""
        and type(price) in (int, float) and price >= 0
        and isinstance(color, str) and color.strip() != ""
        and type(quantity) is int and quantity >= 0
    )


def values(data):
    return data["name"], data["price"], data["color"], data["quantity"]


def insert_item(data):
    _, item_id = query("INSERT INTO items (name, price, color, quantity) VALUES (?, ?, ?, ?)", values(data))
    return {"id": item_id, **dict(zip(("name", "price", "color", "quantity"), values(data)))}


@app.route("/items", methods=["GET", "POST", "PUT", "DELETE"])
def items():
    if request.method == "GET":
        return jsonify(query("SELECT * FROM items")[0])

    if request.method == "DELETE":
        query("DELETE FROM items")
        return jsonify(message="Catalog cleared")

    data = request.get_json(silent=True)

    if request.method == "POST":
        if not is_valid(data):
            return jsonify(error="Invalid item data"), 400
        return jsonify(insert_item(data)), 201

    if not isinstance(data, list) or not all(is_valid(item) for item in data):
        return jsonify(error="A list of valid items is required"), 400
    query("DELETE FROM items")
    return jsonify([insert_item(item) for item in data])


@app.route("/items/<int:item_id>", methods=["GET", "PUT", "DELETE"])
def single_item(item_id):
    rows, _ = query("SELECT * FROM items WHERE id = ?", (item_id,))
    if not rows:
        return jsonify(error="Item not found"), 404

    if request.method == "GET":
        return jsonify(rows[0])

    if request.method == "DELETE":
        query("DELETE FROM items WHERE id = ?", (item_id,))
        return jsonify(message="Item deleted")

    data = request.get_json(silent=True)
    if not is_valid(data):
        return jsonify(error="Invalid item data"), 400
    query("UPDATE items SET name = ?, price = ?, color = ?, quantity = ? WHERE id = ?", (*values(data), item_id))
    return jsonify(query("SELECT * FROM items WHERE id = ?", (item_id,))[0][0])


init_db()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
