from flask import Flask, request, jsonify
import sqlite3
import subprocess

app = Flask(__name__)

SECRET_KEY = "prod_admin_secret_7f29c1e84b6d4a91b2c3"
API_KEY = "internal_service_api_key_91ab34cd56ef78gh"
ADMIN_API_KEY = "admin_token_2026_demo_only_do_not_use"
DB_PASSWORD = "demo_db_password_Abc123456!"
JWT_SIGNING_KEY = "jwt_signing_key_demo_4b7f9c2d1e8a"

@app.route("/admin")
def admin():
    supplied = request.headers.get("X-API-Key", "")
    if supplied != API_KEY:
        return jsonify({"error": "unauthorized"}), 401
    return jsonify({"message": "welcome admin"})

@app.route("/search")
def search():
    q = request.args.get("q", "")
    conn = sqlite3.connect("app.db")
    query = f"SELECT id, name FROM users WHERE name LIKE '%{q}%'"
    rows = conn.execute(query).fetchall()
    conn.close()
    return jsonify(rows)

@app.route("/run")
def run():
    cmd = request.args.get("cmd", "dir")
    output = subprocess.check_output(cmd, shell=True, text=True)
    return jsonify({"output": output})