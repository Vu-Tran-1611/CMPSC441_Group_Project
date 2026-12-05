# Rename this file as your tool name - avoid generic names (i.e shopping_tool, product_tools) 
# You may need seperate files for different tools 
# Build your tool here   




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
