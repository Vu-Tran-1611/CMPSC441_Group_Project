# Rename this file as your tool name - avoid generic names (i.e shopping_tool, product_tools) 
# You may need seperate files for different tools 
# Build your tool here   




#  How to log in (needed by all 3 cart tools)
# The cart APIs change a real shopper's cart on the website, so each call must say whose cart it is.
# You get a cart token once with Postman, save it in the root .env, and every cart call reads it from there.
# The token only works for the cart and expires after 24 hours (then get a new one the same way).
#
# 1. Create an account on the website ({LARAVEL_PUBLIC_URL}, Sign up).
# 2. In Postman, create a new request:
#      Method:   POST
#      URL:      {LARAVEL_API_URL}/api/ai/cart/token
#      Headers:  Accept: application/json
#      Body:     raw -> JSON
#                {"email": "your-account-email", "password": "your-account-password"}
#    (form-data also works, but make sure no value ends with a new line, shown as ↵ in Postman)
#    Click Send. The response looks like this:
#      {
#        "success": true,
#        "token": "12|kQ7...",
#        "token_type": "Bearer",
#        "expires_at": "2026-11-30T22:36:45+00:00",
#        "user": {"id": 1186, "name": "Cart Test"}
#      }
#    Wrong email or password returns status 401: {"success": false, "error": "invalid_credentials", ...}
#    Max 5 tries per minute. Each new token replaces the old one.
# 3. Copy the whole token (with the number and "|") into the root .env:
#      CART_API_TOKEN = 12|kQ7...
#    Never put the token in code or commit your .env.
# 4. In your tools, read it from .env and send it in the header of every cart call:
#      token = os.getenv("CART_API_TOKEN")
#      headers = {"Accept": "application/json", "Authorization": f"Bearer {token}"}
#
# Any cart call with a missing or expired token returns status 401:
# {"message": "Unauthenticated."}
# When that happens, repeat step 2 and replace CART_API_TOKEN in .env.










#  API endpoint
# Get Cart API - Returns every item in the shopper's cart with quantities, prices and totals.
# This is the same cart the shopper sees on the website's cart page.
# Endpoint: GET {LARAVEL_API_URL}/api/ai/cart


# Parameters: none (the token says whose cart it is)

# See the example below:
#
# response = requests.get(
#     f"{LARAVEL_API_URL}/api/ai/cart",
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
#   "count": 2,
#   "total_quantity": 4,
#   "subtotal": 63,
#   "items": [
#     {
#       "cart_item_id": 1,
#       "product_id": 5,
#       "name": "Nestle Ready Meal Bento Box",
#       "variants": {},
#       "quantity": 3,
#       "unit_price": 7,
#       "line_total": 21,
#       "in_stock_qty": 120,
#       "image_url": "https://.../uploads/...nestle-ready-meal-bento-box.jpeg",
#       "url": "https://.../product?product=nestle-ready-meal-bento-box"
#     },
#     {
#       "cart_item_id": 2,
#       "product_id": 17,
#       "name": "Under Armour Hoodie With Cap",
#       "variants": {"color": "Blue", "size": "M: 46kg-55kg"},
#       "quantity": 1,
#       "unit_price": 42,
#       "line_total": 42,
#       "in_stock_qty": 85,
#       "image_url": "https://.../uploads/...jpg",
#       "url": "https://.../product?product=under-armour-hoodie-with-cap"
#     }
#   ]
# }

# - cart_item_id: one row of the cart. The remove API (tool3) needs it.
# - The same product with different variants is 2 rows (e.g. a hoodie in size M and in size L).
# - unit_price: price of one unit now (sale price if a sale is active, plus variant prices); line_total = unit_price x quantity.
# - subtotal: sum of all line_total values (coupons are applied later at checkout on the website).
# - An empty cart returns "count": 0 and "items": [].
