import os
from typing import Any, Dict

import requests
from dotenv import load_dotenv
from langchain.tools import tool

load_dotenv()


@tool
def check_inventory(product_name: str, quantity: int = 1) -> Dict[str, Any]:
    """Check the availability and current price of an e-commerce product.

    Exact product-name matches are checked automatically. For partial matches,
    return the matching candidates so the customer can choose the right item.

    Args:
        product_name: Customer-visible product name or fragment (2–255 characters).
        quantity: Positive integer number of units requested (default 1).

    Returns:
        Inventory status, requested quantity, stock level, current price and
        product link for exact matches, or a list of candidates for partial matches.
    """
    name = product_name.strip() if isinstance(product_name, str) else ""
    if not 2 <= len(name) <= 255:
        return {"status": "invalid_input", "error": "Product name must contain 2–255 characters."}
    if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity < 1:
        return {"status": "invalid_input", "error": "Quantity must be a positive whole number."}

    base_url = (os.getenv("LARAVEL_API_URL") or "").rstrip("/")
    if not base_url:
        return {"status": "configuration_error", "error": "LARAVEL_API_URL is not configured."}

    try:
        response = requests.get(
            f"{base_url}/api/ai/products/availability",
            params={"name": name, "limit": 5},
            headers={"Accept": "application/json"},
            timeout=10,
        )
        response.raise_for_status()
        payload = response.json()
    except (requests.RequestException, ValueError) as exc:
        return {"status": "api_error", "error": f"Inventory lookup failed: {type(exc).__name__}"}

    if not isinstance(payload, dict) or payload.get("success") is not True:
        return {"status": "api_error", "error": "Unexpected inventory API response."}

    items = payload.get("data")
    if not isinstance(items, list):
        return {"status": "api_error", "error": "Invalid product data returned by API."}
    if not payload.get("found") or not items:
        return {"status": "not_found", "product_name": name, "available": False,
                "message": "No matching product was found."}

    def summary(item: dict) -> dict:
        stock = item.get("qty")
        return {
            "product_name": item.get("name"),
            "stock_quantity": stock,
            "current_price": item.get("current_price"),
            "product_url": item.get("url"),
            "available": isinstance(stock, (int, float)) and not isinstance(stock, bool)
                         and stock >= quantity,
        }

    if not all(isinstance(item, dict) for item in items):
        return {"status": "api_error", "error": "Invalid product data returned by API."}

    if payload.get("match_type") == "exact":
        record = summary(items[0])
        if record["stock_quantity"] is None or record["current_price"] is None:
            return {"status": "api_error", "error": "Missing inventory data for this product."}
        return {
            "status": "in_stock" if record["available"] else "insufficient_stock",
            "requested_quantity": quantity, **record,
        }

    return {
        "status": "needs_clarification",
        "requested_name": name,
        "requested_quantity": quantity,
        "message": "Partial product name match; ask the customer to select the exact product.",
        "candidates": [summary(item) for item in items],
    }

#  API endpoint
# Product Availability API - Returns the stock quantity and price of products, looked up by name or product id.
# With a quantity, it also says whether enough units are in stock.
# Endpoint: GET {LARAVEL_API_URL}/api/ai/products/availability


# Parameters:  Required                  Description
# name:        Yes, if no product_id     Product name, 2-255 characters. An exact name is matched first; otherwise similar names
#                                        are returned (spelling mistakes and plurals are tolerated).
# product_id:  Yes, if no name           Product id (e.g. from an earlier search). Returns that one product.
# quantity:    No                        How many units the customer wants, 1-1000. Adds requested_quantity and enough_in_stock.
# limit:       No                        Maximum number of results for a name search, 1-20 (default 5).
# 

  
# See three examples below:
#
# params = {"name": "Nike Summer Cotton T-Shirt"}   
# response = requests.get(
#     f"{LARAVEL_API_URL}/api/ai/products/availability",
#     params=params,
#     headers={"Accept": "application/json"},
#     timeout=10,
# )
# jsonResponse = response.json() 
# 
# jsonResponse will look like this: 
# 
# jsonResponse
# {
#   "success": true,
#   "found": true,
#   "match_type": "exact",
#   "count": 1,
#   "data": [{
#     "id": 6,
#     "name": "Nike Summer Cotton T-Shirt",
#     "qty": 120,
#     "in_stock": true,
#     "price": 25,
#     "offer_price": 20,
#     "is_on_sale": false,
#     "current_price": 25,
#     "url": "https://.../product?product=nike-summer-cotton-t-shirt"
#   }]
# }

# - found: false if no product matches (data is then empty).
# - match_type: exact, partial (the name only partly matched, so confirm with the user) or none.
# - current_price: the price the customer pays now (the offer price when a sale is active).
# - requested_quantity, enough_in_stock: only present when quantity is sent; enough_in_stock is true when qty >= quantity.



# params = {"name": "God of War"}   
# response = requests.get(
#     f"{LARAVEL_API_URL}/api/ai/products/availability",
#     params=params,
#     headers={"Accept": "application/json"},
#     timeout=10,
# )
# jsonResponse = response.json()  

# jsonResponse will look like this:
# jsonResponse
# {
#     "success": true,
#     "query": {
#         "name": "God of War",
#         "limit": 5
#     },
#     "found": true,
#     "match_type": "partial",
#     "count": 5,
#     "data": [
#         {
#             "id": 243,
#             "name": "Sony God of War 2 (2007) Disc",
#             "qty": 82,
#             "in_stock": true,
#             "price": 59,
#             "offer_price": 49,
#             "is_on_sale": false,
#             "current_price": 59,
#             "url": "https://...../product?product=sony-god-of-war-2-2007-disc"
#         },
#         {
#             "id": 67,
#             "name": "Sony God of War Ragnarok PS5 Game Disc",
#             "qty": 90,
#             "in_stock": true,
#             "price": 69,
#             "offer_price": 57,
#             "is_on_sale": false,
#             "current_price": 69,
#             "url": "https://...../product?product=sony-god-of-war-ragnarok-ps5-game-disc"
#         },
#         {
#             "id": 244,
#             "name": "Sony God of War 3 PS4 Hits Edition Game Disc",
#             "qty": 88,
#             "in_stock": true,
#             "price": 29,
#             "offer_price": 24,
#             "is_on_sale": false,
#             "current_price": 29,
#             "url": "https://...../product?product=sony-god-of-war-3-ps4-hits-edition-game-disc"
#         },
#         {
#             "id": 242,
#             "name": "Sony God of War PSP Ghost of Sparta Disc (2010)",
#             "qty": 70,
#             "in_stock": true,
#             "price": 69,
#             "offer_price": 58,
#             "is_on_sale": false,
#             "current_price": 69,
#             "url": "https://...../product?product=sony-god-of-war-psp-ghost-of-sparta-disc-2010"
#         },
#         {
#             "id": 241,
#             "name": "Sony God of War PS2 Chains of Olympus Disc (2008)",
#             "qty": 95,
#             "in_stock": true,
#             "price": 39,
#             "offer_price": 32,
#             "is_on_sale": false,
#             "current_price": 39,
#             "url": "https://...../product?product=sony-god-of-war-ps2-chains-of-olympus-disc-2008"
#         }
#     ]
# }


# params = {"product_id": 157, "quantity": 10}
# response = requests.get(
#     f"{LARAVEL_API_URL}/api/ai/products/availability",
#     params=params,
#     headers={"Accept": "application/json"},
#     timeout=10,
# )
# jsonResponse = response.json()

# jsonResponse will look like this:
# jsonResponse
# {
#     "success": true,
#     "query": {"product_id": 157, "quantity": 10},
#     "found": true,
#     "match_type": "exact",
#     "count": 1,
#     "data": [{
#         "id": 157,
#         "name": "Takis Fuego Rolled Tortilla Chips",
#         "qty": 4,
#         "in_stock": true,
#         "price": 4,
#         "offer_price": 3,
#         "is_on_sale": false,
#         "current_price": 4,
#         "url": "https://...../product?product=takis-fuego-rolled-tortilla-chips",
#         "requested_quantity": 10,
#         "enough_in_stock": false
#     }]
# }
