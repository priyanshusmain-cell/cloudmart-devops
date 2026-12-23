import json
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

products = {
    "Laptop Stand": 1599,
    "USB Hub": 1299,
    "Desk Mat": 699,
    "Keyboard": 2499,
    "Mouse": 899
}

with sqlite3.connect("orders.db") as db:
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
        elif self.path == "/api/products":
            self.reply(products)
        elif self.path == "/api/orders":
            with sqlite3.connect("orders.db") as db:
                self.reply(db.execute("SELECT * FROM orders").fetchall())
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

        with sqlite3.connect("orders.db") as db:
            db.execute("INSERT INTO orders(product,price) VALUES (?,?)",
                       (product, price))
        self.reply({"message": "Order placed successfully!"}, 201)

server = ThreadingHTTPServer(("127.0.0.1", 8000), Handler)
print("CloudMart running at http://localhost:8000")
server.serve_forever()
