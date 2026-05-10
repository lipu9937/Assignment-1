from django.test import TestCase, Client
from .models import Product
import json


class AddToCartTests(TestCase):

    def setUp(self):
        self.client = Client()
        self.product = Product.objects.create(
            name="Phone",
            price=20000,
            stock=5
        )

    def test_add_success(self):
        response = self.client.post(
            "/api/add-to-cart/",
            json.dumps({"product_id": self.product.id, "quantity": 1}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 200)

    def test_out_of_stock(self):
        self.product.stock = 0
        self.product.save()

        response = self.client.post(
            "/api/add-to-cart/",
            json.dumps({"product_id": self.product.id, "quantity": 1}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)

    def test_product_not_found(self):
        response = self.client.post(
            "/api/add-to-cart/",
            json.dumps({"product_id": 99}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 404)

    def test_quantity_more_than_stock(self):
        response = self.client.post(
            "/api/add-to-cart/",
            json.dumps({"product_id": self.product.id, "quantity": 10}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)

    def test_default_quantity(self):
        response = self.client.post(
            "/api/add-to-cart/",
            json.dumps({"product_id": self.product.id}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 200)

    def test_negative_quantity(self):
        response = self.client.post(
            "/api/add-to-cart/",
            json.dumps({"product_id": self.product.id, "quantity": -1}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)

    def test_zero_quantity(self):
        response = self.client.post(
            "/api/add-to-cart/",
            json.dumps({"product_id": self.product.id, "quantity": 0}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)

    def test_invalid_json(self):
        response = self.client.post(
            "/api/add-to-cart/",
            "wrong",
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)

    def test_missing_product_id(self):
        response = self.client.post(
            "/api/add-to-cart/",
            json.dumps({"quantity": 1}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)

    # def test_get_method_not_allowed(self):
    #     response = self.client.get("/api/add-to-cart/")
    #     self.assertEqual(response.status_code, 200)