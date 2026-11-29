# Rename this file as your tool name - avoid generic names (i.e shopping_tool, product_tools) 
# You may need seperate files for different tools 
# Build your tool here   




#  API endpoint
# Add To Cart API - Adds a product to the shopper's cart, found by product_id or by name.
# Adding the same product with the same variants again raises its quantity instead of adding a new row.
# Endpoint: POST {LARAVEL_API_URL}/api/ai/cart/items
# Needs the token from tool1.py ("How to log in").


# Parameters:  Required                  Description
# product_id:  Yes, if no name           Product id (e.g. from the product availability API).
# name:        Yes, if no product_id     Product name, 2-255 characters. An exact name is matched first, otherwise names
#                                        that contain the text. If several products match, nothing is added (see below).
# quantity:    No                        How many to add, 1-100 (default 1). The cart can't hold more than the stock.
# variants:    Only if the product       Chosen option per variant, e.g. {"color": "Blue", "size": "M: 46kg-55kg"}.
#              has variants              Not case sensitive. If missing or wrong, nothing is added and the options are returned.

# See two examples below:
#
# body = {"product_id": 5, "quantity": 2}
# response = requests.post(
#     f"{LARAVEL_API_URL}/api/ai/cart/items",
#     json=body,
#     headers={"Accept": "application/json", "Authorization": f"Bearer {token}"},
#     timeout=10,
# )
# jsonResponse = response.json()
#
# jsonResponse will look like this (status 201):
#
# jsonResponse
# {
#   "success": true,
#   "message": "Added Nestle Ready Meal Bento Box to the cart.",
#   "item": {
#     "cart_item_id": 1,
#     "product_id": 5,
#     "name": "Nestle Ready Meal Bento Box",
#     "variants": {},
#     "quantity": 2,
#     "unit_price": 7,
#     "line_total": 14,
#     "in_stock_qty": 120,
#     "image_url": "https://.../uploads/...nestle-ready-meal-bento-box.jpeg",
#     "url": "https://.../product?product=nestle-ready-meal-bento-box"
#   },
#   "cart": {"count": 1, "total_quantity": 2, "subtotal": 14}
# }



# body = {"name": "Under Armour Hoodie With Cap", "variants": {"color": "blue", "size": "M: 46kg-55kg"}}
# response = requests.post(
#     f"{LARAVEL_API_URL}/api/ai/cart/items",
#     json=body,
#     headers={"Accept": "application/json", "Authorization": f"Bearer {token}"},
#     timeout=10,
# )
# jsonResponse = response.json()
#
# jsonResponse (status 201)
# {
#   "success": true,
#   "message": "Added Under Armour Hoodie With Cap to the cart.",
#   "item": {"cart_item_id": 2, "name": "Under Armour Hoodie With Cap", "variants": {"color": "Blue", "size": "M: 46kg-55kg"}, "quantity": 1, "unit_price": 42, ...},
#   "cart": {"count": 2, "total_quantity": 3, "subtotal": 56}
# }


# When nothing is added, "success" is false and "error" says why:
#
# Variant missing or wrong -> status 422 (ask the user to pick from variant_options, then call again)
# {"success": false, "error": "variant_required", "message": "Please choose one color for this product.",
#  "variant_options": {"color": ["Black", "Blue", "Gray"], "size": ["M: 35kg-45kg", "M: 46kg-55kg", "M: 56kg-65kg", "M: 66kg-75kg"]}}
#
# Several products match the name -> status 409 (ask the user which one, then call again with its product_id)
# {"success": false, "error": "ambiguous_name", "message": "Several products match this name. Ask the user which one, then send its product_id.",
#  "candidates": [{"product_id": 26, "name": "Puma Casual Street Hoodie", "url": "https://.../product?product=puma-casual-street-hoodie"}, ...]}
#
# No product matches -> status 404
# {"success": false, "error": "product_not_found", "message": "No product matches \"zzzqqq\"."}
#
# Not enough stock -> status 422 (available_qty is the stock left)
# {"success": false, "error": "not_enough_stock", "message": "Only 120 left in stock.", "available_qty": 120}
#
# Product not for sale anymore -> status 404
# {"success": false, "error": "product_unavailable", "message": "This product is not available."}
