# 🛒 Assignment: Product Out Of Stock Still Adding To Cart

## 📌 Problem Statement

In our e-commerce application, users are able to add products to the cart even when the product stock is unavailable.

This is a **real-world backend bug**.

Your task is to fix the backend API so that:

✅ Out-of-stock products cannot be added to cart  
✅ All backend test cases pass  
✅ Proper validations are implemented  

---

## 🎯 Objective

You must implement a **Class-Based View** in Django that:

- Adds products to cart
- Validates product stock
- Handles API errors correctly
- Passes all automated test cases

---

## 🧰 Tech Stack

- Django (Backend)
- Django ORM
- Django Test Framework
- React + Vite (Frontend - optional)

---


---

## 🚨 Rules

✅ Modify **only** `views.py`  
❌ Do NOT modify `tests.py`  
❌ Do NOT modify models  
❌ Do NOT hardcode responses  

---

## 🧩 Your Task

Complete the `AddToCartView` in:


You must implement:

### ✅ Required Features

1. Parse JSON request body
2. Validate required fields
3. Handle invalid JSON
4. Validate quantity
5. Handle product not found
6. Prevent adding out-of-stock products
7. Reduce stock after adding to cart
8. Return proper HTTP status codes

---

## 📡 Expected API

### Endpoint

---



### Request Body

POST /api/add-to-cart/
```json
{
  "product_id": 1,
  "quantity": 2
}

Success Response
{
  "message": "Product added to cart"
}


Error Responses
Invalid JSON: 400 Bad Request


🧪 Running Tests
python manage.py test