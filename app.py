import os
import time
import json
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = os.getenv("HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", "8000"))
DB_PATH = os.getenv("DB_PATH", "orders.db")


USE_POSTGRES = bool(os.getenv("DB_HOST"))

def get_connection():
    if USE_POSTGRES:
        import psycopg
        return psycopg.connect(
            host=os.environ["DB_HOST"],
            port=int(os.getenv("DB_PORT", "5432")),
            dbname=os.environ["POSTGRES_DB"],
            user=os.environ["POSTGRES_USER"],
            password=os.environ["POSTGRES_PASSWORD"],
            connect_timeout=5
        )
    return sqlite3.connect(DB_PATH)


def startup_connection():
    if not USE_POSTGRES:
        return get_connection()

    import psycopg

    max_attempts = 8

    for attempt in range(1, max_attempts + 1):
        try:
            connection = get_connection()
            print("Database connection established", flush=True)
            return connection

        except psycopg.OperationalError:
            if attempt == max_attempts:
                print("Database connection failed after retries", flush=True)
                raise

            delay = min(2 ** (attempt - 1), 15)

            print(
                f"Database unavailable. Attempt {attempt}/{max_attempts}. "
                f"Retrying in {delay} seconds.",
                flush=True
            )

            time.sleep(delay)


products = {
    "Laptop Stand": 1599,
    "USB Hub": 1299,
    "Desk Mat": 699,
    "Keyboard": 2499,
    "Mouse": 899
}

with startup_connection() as db:
    if USE_POSTGRES:
        db.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                product TEXT NOT NULL,
                price INTEGER NOT NULL
            )
        """)
    else:
        db.execute("CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY, product TEXT, price INTEGER)")

class Handler(BaseHTTPRequestHandler):
    def reply(self, data, status=200):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            with open("index.html", "rb") as file:
                self.wfile.write(file.read())
        elif self.path == "/health":
            self.reply({"status": "healthy"})
        elif self.path == "/ready":
            try:
                with get_connection() as db:
                    db.execute("SELECT 1").fetchone()
                self.reply({"status": "ready"})
            except Exception:
                self.reply({"status": "not ready"}, 503)
        elif self.path == "/api/products":
            self.reply(products)
        elif self.path == "/api/orders":
            with get_connection() as db:
                self.reply(db.execute("SELECT * FROM orders ORDER BY id").fetchall())
        else:
            self.reply({"error": "Not found"}, 404)

    def do_POST(self):
        if self.path != "/api/orders":
            return self.reply({"error": "Not found"}, 404)
        try:
            size = int(self.headers.get("Content-Length", 0))
            if not 0 < size <= 1024:
                raise ValueError
            product = json.loads(self.rfile.read(size))["product"]
            price = products[product]
        except (ValueError, KeyError, TypeError):
            return self.reply({"error": "Invalid product"}, 400)

        with get_connection() as db:
            db.execute("INSERT INTO orders(product,price) VALUES (%s,%s)"
                       if USE_POSTGRES else
                       "INSERT INTO orders(product,price) VALUES (?,?)",
                       (product, price))
        self.reply({"message": "Order placed successfully!"}, 201)

server = ThreadingHTTPServer((HOST, PORT), Handler)
print(f"CloudMart listening on {HOST} port {PORT}", flush=True)
server.serve_forever()
