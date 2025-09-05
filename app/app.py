from flask import Flask
import mysql.connector
import os
import time

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "db")
DB_USER = os.getenv("DB_USER", "root")
DB_PASS = os.getenv("DB_PASS", "pass")
DB_NAME = os.getenv("DB_NAME", "testdb")

def get_db_connection(retries=10, delay=2):
    last_exc = None
    for i in range(retries):
        try:
            conn = mysql.connector.connect(
                host=DB_HOST,
                user=DB_USER,
                password=DB_PASS,
                database=DB_NAME,
                connection_timeout=5
            )
            return conn
        except Exception as e:
            last_exc = e
            time.sleep(delay)
    raise last_exc

@app.route("/")
def home():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT NOW();")
        now = cursor.fetchone()
        cursor.execute("SELECT COUNT(*) FROM messages;")
        count = cursor.fetchone()
        cursor.close()
        conn.close()
        return f"MySQL OK — time: {now[0]} — messages in table: {count[0]}"
    except Exception as e:
        return f"DB connection error: {str(e)}", 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

