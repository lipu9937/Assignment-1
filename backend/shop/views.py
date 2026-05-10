# from django.views import View
# from django.http import JsonResponse


# class AddToCartView(View):
#     """
#     ==========================================
#     ASSIGNMENT: Product Out Of Stock Bug
#     ==========================================

#     Current Situation:
#     ------------------
#     This API is completely broken.

#     Your job is to IMPLEMENT the full logic
#     so that ALL backend test cases pass.

#     IMPORTANT RULES:
#     ------------------
#     ✅ Use Class-Based View
#     ✅ Modify ONLY this file
#     ❌ Do NOT change tests.py
#     ❌ Do NOT change models

#     Expected Behaviour:
#     ------------------
#     - Accept POST request
#     - Add product to cart
#     - Prevent out-of-stock purchases
#     - Handle all errors properly
#     """

#     def post(self, request):

#         # =====================================
#         # TODO 1: Parse JSON Body
#         # =====================================
#         # Read request.body
#         # Convert JSON → Python dictionary
#         #
#         # If JSON is invalid:
#         # return JsonResponse({"error": "Invalid JSON"}, status=400)


#         # =====================================
#         # TODO 2: Validate Required Fields
#         # =====================================
#         # Extract:
#         #   product_id
#         #   quantity (default = 1)
#         #
#         # If product_id missing → return 400


#         # =====================================
#         # TODO 3: Validate Quantity
#         # =====================================
#         # Rules:
#         # - must be integer
#         # - must be greater than 0
#         #
#         # Otherwise return status 400


#         # =====================================
#         # TODO 4: Fetch Product Safely
#         # =====================================
#         # Retrieve Product using product_id
#         #
#         # If product does not exist:
#         # return JsonResponse(..., status=404)


#         # =====================================
#         # TODO 5: Fix MAIN BUG (Stock Validation)
#         # =====================================
#         # Prevent adding to cart if:
#         #
#         #     product.stock < quantity
#         #
#         # Return:
#         # {"error": "Product is out of stock"}
#         # status = 400


#         # =====================================
#         # TODO 6: Create Cart Item
#         # =====================================
#         # Create Cart object ONLY after validation


#         # =====================================
#         # TODO 7: Update Product Stock
#         # =====================================
#         # Reduce stock after successful add:
#         #
#         # product.stock -= quantity
#         # product.save()


#         # =====================================
#         # TODO 8: Return Success Response
#         # =====================================
#         # return JsonResponse(
#         #     {"message": "Product added to cart"},
#         #     status=200
#         # )


#         # 🚨 TEMPORARY RESPONSE (INTENTIONALLY WRONG)
#         # This makes sure NO tests pass initially.
#         return JsonResponse(
#             {"detail": "Not implemented"},
#             status=501
#         )

