import os
from typing import Any, Dict

import requests
from dotenv import load_dotenv
from langchain.tools import tool


 
load_dotenv()

@tool
def check_inventory(product_name: str, quantity: int = 1) -> Dict[str, Any]:
    """Check whether the requested quantity of a store product is available.

    Search by the product's customer-visible name, not its internal ID.
    Exact matches are checked automatically. Partial matches are returned as
    candidates; ask the customer which product they mean before claiming one
    particular candidate is the requested item.

    Args:
        product_name: Product name or name fragment (2–255 characters).
        quantity: Number of units the customer wants (positive integer).

    Returns:
        A dictionary with status, availability, current price, stock quantity,
        and product URL for exact matches; or a candidate list for partial matches.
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
    items = payload.get("data", [])
    if not payload.get("found") or not items:
        return {"status": "not_found", "product_name": name, "available": False, "message": "No matching product was found."}

    def summary(item):
        stock = item.get("qty")
        return {
            "product_name": item.get("name"),
            "stock_quantity": stock,
            "current_price": item.get("current_price"),
            "product_url": item.get("url"),
            "available": isinstance(stock, (int, float)) and stock >= quantity,
        }

    if payload.get("match_type") == "exact" and len(items) >= 1:
        record = summary(items[0])
        return {
            "status": "in_stock" if record["available"] else "insufficient_stock",
            "requested_quantity": quantity,
            **record,
        }

    # Partial matches are ambiguous: don't pretend the first result is the right product.
    return {
        "status": "needs_clarification",
        "requested_name": name,
        "requested_quantity": quantity,
        "message": "Multiple or partial product matches; ask the user to select the exact product.",
        "candidates": [summary(item) for item in items],
    }

#  API endpoint
# Product Availability API - Returns the stock quantity and price of products, looked up by name. 
# Endpoint: GET {LARAVEL_API_URL}/api/ai/products/availability


# Parameters: Required   Description
# name:        Yes       Product name, 2–255 characters. An exact name is matched first; otherwise products whose name contains 
#                        the text are returned.                                                                                
# limit:       No        Maximum number of results, 1–20 (default 5).
# 

  
# See two examples below:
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
