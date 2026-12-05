# Rename this file as your tool name - avoid generic names (i.e shopping_tool, product_tools) 
# You may need seperate files for different tools 
# Build your tool here   

import os
from pathlib import Path
from typing import Any, Dict, Optional

import requests
from dotenv import load_dotenv
from langchain.tools import tool



load_dotenv(Path(__file__).resolve().parents[4] / ".env")

@tool
def check_restock_date(
    product_name: str = "", quantity: int = 1, product_id: Optional[int] = None
) -> Dict[str, Any]:
    """Check a store product's next scheduled restock and incoming quantity.

    Provide the product name, or a product ID for an unambiguous lookup.
    Restock dates are returned only when the store API reports a schedule.

    Args:
        product_name: Product name or search phrase; optional with product_id.
        quantity: Requested units, 1 through 1000 (default 1).
        product_id: Exact store product ID; optional when a name is supplied.
    """
    if type(quantity) is not int or not 1 <= quantity <= 1000:
        return {"status": "invalid_input", "message": "Quantity must be between 1 and 1000."}

    name = product_name.strip() if isinstance(product_name, str) else ""
    if product_id is not None:
        if type(product_id) is not int or product_id <= 0:
            return {"status": "invalid_input", "message": "Product ID must be a positive integer."}
        params = {"product_id": product_id, "quantity": quantity}
    else:
        if not 2 <= len(name) <= 255:
            return {"status": "invalid_input", "message": "Product name must contain 2–255 characters."}
        params = {"name": name, "quantity": quantity, "limit": 5}

    base_url = (os.getenv("LARAVEL_API_URL") or "").rstrip("/")
    if not base_url:
        return {"status": "configuration_error", "message": "LARAVEL_API_URL is not configured."}

    try:
        response = requests.get(
            f"{base_url}/api/ai/products/restock",
            params=params,
            headers={"Accept": "application/json"},
            timeout=10,
        )
        response.raise_for_status()
        payload = response.json()
    except (requests.RequestException, ValueError) as error:
        return {"status": "api_error", "message": f"Restock lookup failed: {type(error).__name__}"}

    if not isinstance(payload, dict) or payload.get("success") is not True:
        return {"status": "api_error", "message": "Unexpected restock API response."}
    items = payload.get("data")
    if not isinstance(items, list) or not all(isinstance(item, dict) for item in items):
        return {"status": "api_error", "message": "Invalid product data returned by API."}
    if not payload.get("found") or not items:
        return {"status": "not_found", "product_name": name or None, "message": "No matching product was found.", "source": "api"}

    if payload.get("match_type") != "exact" or len(items) != 1:
        return {
            "status": "needs_clarification",
            "requested_name": name or None,
            "requested_quantity": quantity,
            "candidates": [
                {"product_id": item.get("product_id"), "product_name": item.get("name")}
                for item in items
            ],
            "message": "Please select the exact product.",
            "source": "api",
        }

    item = items[0]
    restock = item.get("restock")
    if restock is not None and not isinstance(restock, dict):
        return {"status": "api_error", "message": "Invalid restock data returned by API."}
    if restock is not None and (not restock.get("expected_date") or type(restock.get("quantity")) is not int):
        return {"status": "api_error", "message": "Incomplete restock information returned by API."}

    return {
        "status": "restock_scheduled" if restock is not None else "no_restock_scheduled",
        "product_id": item.get("product_id"),
        "product_name": item.get("name"),
        "requested_quantity": item.get("requested_quantity", quantity),
        "current_stock": item.get("current_stock"),
        "enough_in_stock": item.get("enough_in_stock"),
        "estimated_restock_date": restock["expected_date"] if restock else None,
        "expected_restock_quantity": restock["quantity"] if restock else None,
        "enough_after_restock": item.get("enough_after_restock"),
        "product_url": item.get("url"),
        "message": item.get("message") or ("Next scheduled restock found." if restock else "No restock is scheduled for this product."),
        "source": "api",
    }



#  API endpoint
# Product Restock API - Returns a product's current stock and its next expected delivery (restock date and quantity),
# looked up by name or id. If no delivery is scheduled, restock is null and message explains it (no date is made up).
# Endpoint: GET {LARAVEL_API_URL}/api/ai/products/restock


# Parameters:  Required                  Description
# name:        Yes, if no product_id     Product name, 2-255 characters. An exact name is matched first; otherwise similar names
#                                        are returned (spelling mistakes and plurals are tolerated).
# product_id:  Yes, if no name           Product id (e.g. from the availability API). Returns that one product.
# quantity:    No                        How many units the customer wants, 1-1000. Used for enough_in_stock and enough_after_restock.
# limit:       No                        Maximum number of results for a name search, 1-20 (default 5).

# See three examples below:
#
# params = {"name": "Apple iPhone 16 Pro Max Smartphone", "quantity": 10}
# response = requests.get(
#     f"{LARAVEL_API_URL}/api/ai/products/restock",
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
#   "query": {"name": "Apple iPhone 16 Pro Max Smartphone", "quantity": 10, "limit": 5},
#   "found": true,
#   "match_type": "exact",
#   "count": 1,
#   "data": [{
#     "product_id": 189,
#     "name": "Apple iPhone 16 Pro Max Smartphone",
#     "current_stock": 0,
#     "in_stock": false,
#     "requested_quantity": 10,
#     "enough_in_stock": false,
#     "restock": {"expected_date": "2027-01-20", "quantity": 40},
#     "enough_after_restock": true,
#     "message": null,
#     "url": "https://.../product?product=apple-iphone-16-pro-max-smartphone"
#   }]
# }

# - restock: the next scheduled delivery from today on (expected_date is YYYY-MM-DD). Cancelled, received and past
#   deliveries are ignored.
# - enough_in_stock: current_stock covers requested_quantity (null when no quantity was sent).
# - enough_after_restock: current_stock + restock.quantity covers requested_quantity (null when no quantity was sent or
#   no restock is scheduled).



# params = {"name": "Samsung Galaxy S25 Ultra Smartphone"}
# response = requests.get(
#     f"{LARAVEL_API_URL}/api/ai/products/restock",
#     params=params,
#     headers={"Accept": "application/json"},
#     timeout=10,
# )
# jsonResponse = response.json()
#
# jsonResponse (no restock scheduled)
# {
#   "success": true,
#   "found": true,
#   "match_type": "exact",
#   "count": 1,
#   "data": [{
#     "product_id": 197,
#     "name": "Samsung Galaxy S25 Ultra Smartphone",
#     "current_stock": 0,
#     "in_stock": false,
#     "requested_quantity": null,
#     "enough_in_stock": null,
#     "restock": null,
#     "enough_after_restock": null,
#     "message": "No restock is scheduled for this product.",
#     "url": "https://.../product?product=samsung-galaxy-s25-ultra-smartphone"
#   }]
# }



# params = {"product_id": 157, "quantity": 5}
# response = requests.get(
#     f"{LARAVEL_API_URL}/api/ai/products/restock",
#     params=params,
#     headers={"Accept": "application/json"},
#     timeout=10,
# )
# jsonResponse = response.json()
#
# jsonResponse (low stock, a delivery is coming)
# {
#   "success": true,
#   "found": true,
#   "match_type": "exact",
#   "count": 1,
#   "data": [{
#     "product_id": 157,
#     "name": "Takis Fuego Rolled Tortilla Chips",
#     "current_stock": 4,
#     "in_stock": true,
#     "requested_quantity": 5,
#     "enough_in_stock": false,
#     "restock": {"expected_date": "2026-12-18", "quantity": 100},
#     "enough_after_restock": true,
#     "message": null,
#     "url": "https://.../product?product=takis-fuego-rolled-tortilla-chips"
#   }]
# }

# - match_type: exact, partial (several or similar names, so ask the customer which one they mean, then call again
#   with its product_id) or none (found is false and data is empty).
# - Demo data: iPhone 16 Pro Max (0 in stock, restock 2027-01-20), Takis Fuego (4, restock 2026-12-18),
#   Lay's Sour Cream & Onion (6, restock 2027-01-08), Samsung Galaxy S25 Ultra (0, no restock).
