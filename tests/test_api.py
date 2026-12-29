import json
import os
import unittest
import urllib.request
import urllib.error

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:8000")


class TestCloudMart(unittest.TestCase):

    def test_homepage(self):
        with urllib.request.urlopen(BASE_URL, timeout=5) as response:
            self.assertEqual(response.status, 200)
            self.assertIn("CloudMart", response.read().decode())

    def test_health(self):
        with urllib.request.urlopen(
            BASE_URL + "/health", timeout=5
        ) as response:
            data = json.load(response)
            self.assertEqual(response.status, 200)
            self.assertEqual(data["status"], "healthy")

    def test_readiness(self):
        with urllib.request.urlopen(
            BASE_URL + "/ready", timeout=7
        ) as response:
            data = json.load(response)
            self.assertEqual(response.status, 200)
            self.assertEqual(data["status"], "ready")

    def test_products(self):
        with urllib.request.urlopen(
            BASE_URL + "/api/products", timeout=5
        ) as response:
            data = json.load(response)
            self.assertEqual(response.status, 200)
            self.assertIsInstance(data, dict)
            self.assertIn("Keyboard", data)
            self.assertEqual(data["Keyboard"], 2499)

    def test_orders(self):
        with urllib.request.urlopen(
            BASE_URL + "/api/orders", timeout=5
        ) as response:
            data = json.load(response)
            self.assertEqual(response.status, 200)
            self.assertIsInstance(data, list)

    def test_invalid_endpoint(self):
        with self.assertRaises(urllib.error.HTTPError) as error:
            urllib.request.urlopen(
                BASE_URL + "/invalid", timeout=5
            )
        self.assertEqual(error.exception.code, 404)

    def test_invalid_product(self):
        payload = json.dumps({
            "product": "InvalidProduct"
        }).encode()

        request = urllib.request.Request(
            BASE_URL + "/api/orders",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with self.assertRaises(urllib.error.HTTPError) as error:
            urllib.request.urlopen(request, timeout=5)

        self.assertEqual(error.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
