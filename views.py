
from django.views import View
from django.http import JsonResponse
from .models import Product, Cart
import json


class AddToCartView(View):

    def post(self, request):

        # ==============================
        # 1️⃣ Handle Invalid JSON
        # ==============================
        try:
            data = json.loads(request.body)
        except Exception:
            return JsonResponse({"error": "Invalid JSON"}, status=400)

        # ==============================
        # 2️⃣ Validate product_id
        # ==============================
        product_id = data.get("product_id")
        quantity = data.get("quantity", 1)

        if not product_id:
            return JsonResponse(
                {"error": "product_id required"},
                status=400
            )

        # ==============================
        # 3️⃣ Validate Quantity
        # ==============================
        if not isinstance(quantity, int) or quantity <= 0:
            return JsonResponse(
                {"error": "Invalid quantity"},
                status=400
            )

        # ==============================
        # 4️⃣ Fetch Product Safely
        # ==============================
        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return JsonResponse(
                {"error": "Product not found"},
                status=404
            )

        # ==============================
        # 5️⃣ Stock Validation (MAIN FIX)
        # ==============================
        if product.stock < quantity:
            return JsonResponse(
                {"error": "Product is out of stock"},
                status=400
            )

        # ==============================
        # 6️⃣ Create Cart Item
        # ==============================
        Cart.objects.create(
            product=product,
            quantity=quantity
        )

        # ==============================
        # 7️⃣ Reduce Stock
        # ==============================
        product.stock -= quantity
        product.save()

        # ==============================
        # 8️⃣ Success Response
        # ==============================
        return JsonResponse(
            {"message": "Product added to cart"},
            status=200
        )