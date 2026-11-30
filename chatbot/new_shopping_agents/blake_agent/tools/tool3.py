# Rename this file as your tool name - avoid generic names (i.e shopping_tool, product_tools) 
# You may need seperate files for different tools 
# Build your tool here   




#  API endpoint
# Remove From Cart API - Removes an item from the shopper's cart, or only lowers its quantity.
# Endpoint: DELETE {LARAVEL_API_URL}/api/ai/cart/items/{cart_item_id}
# Needs the token from tool1.py ("How to log in"). Get cart_item_id from the Get Cart API (tool1.py) first.


# Parameters:     Required   Description
# cart_item_id:   Yes        In the URL. The row to change, from the Get Cart API.
# quantity:       No         How many to take away. Leave it out (or send the full quantity or more) to remove the whole row.

# See two examples below. Both use this cart from the Get Cart API (tool1.py):
#   cart_item_id 1 = Nestle Ready Meal Bento Box, quantity 3
#   cart_item_id 2 = Under Armour Hoodie With Cap, quantity 1
#
# Lower the Bento Box quantity by 2 (3 -> 1)
# cart_item_id = 1    # which row, taken from the Get Cart API
# response = requests.delete(
#     f"{LARAVEL_API_URL}/api/ai/cart/items/{cart_item_id}",
#     params={"quantity": 2},    # how many to take away
#     headers={"Accept": "application/json", "Authorization": f"Bearer {token}"},
#     timeout=10,
# )
# jsonResponse = response.json()
#
# jsonResponse will look like this:
#
# jsonResponse
# {
#   "success": true,
#   "removed": false,
#   "message": "Lowered the quantity to 1.",
#   "item": {"cart_item_id": 1, "product_id": 5, "name": "Nestle Ready Meal Bento Box", "variants": {}, "quantity": 1, "unit_price": 7, "line_total": 7, ...},
#   "cart": {"count": 2, "total_quantity": 2, "subtotal": 49}
# }



# Remove the whole Bento Box row (no quantity sent)
# cart_item_id = 1
# response = requests.delete(
#     f"{LARAVEL_API_URL}/api/ai/cart/items/{cart_item_id}",
#     headers={"Accept": "application/json", "Authorization": f"Bearer {token}"},
#     timeout=10,
# )
# jsonResponse = response.json()
#
# jsonResponse
# {
#   "success": true,
#   "removed": true,
#   "message": "Removed the item from the cart.",
#   "item": null,
#   "cart": {"count": 1, "total_quantity": 1, "subtotal": 42}
# }

# - removed: true when the whole row is gone, false when only the quantity went down.
# - The id is not in this shopper's cart (already removed, or someone else's) -> status 404:
#   {"success": false, "error": "item_not_found", "message": "This item is not in your cart."}
