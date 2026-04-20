from flask import Flask, request, jsonify
import sqlite3
import subprocess

app = Flask(__name__)
DB_PATH = "app.db"
ADMIN_API_KEY = "demo-hardcoded-secret-key"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


@app.route("/")
def home():
    return jsonify({"message": "insecure demo app"})


@app.route("/search")
def search():
    q = request.args.get("q", "")

    conn = get_connection()
    query = f"SELECT id, name FROM users WHERE name LIKE '%{q}%'"
    rows = conn.execute(query).fetchall()
    conn.close()

    return jsonify([dict(row) for row in rows])


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    output = subprocess.check_output(f"ping -n 1 {host}", shell=True, text=True)
    return jsonify({"output": output})


if __name__ == "__main__":
    init_db()
    app.run(debug=True)