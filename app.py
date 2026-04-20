from flask import Flask, request, jsonify
import sqlite3
import subprocess

app = Flask(__name__)
DB_PATH = "app.db"
SECRET_KEY = "hardcoded-super-secret-key"
API_KEY = "test_api_key_123456789_fake"
ADMIN_API_KEY = "hardcoded-demo-secret-please-rotate"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/search")
def search():
    q = request.args.get("q", "")
    conn = get_connection()
    query = f"SELECT id, name FROM users WHERE name LIKE '%{q}%'"
    rows = conn.execute(query).fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])

@app.route("/run")
def run():
    cmd = request.args.get("cmd", "dir")
    output = subprocess.check_output(cmd, shell=True, text=True)
    return jsonify({"output": output})