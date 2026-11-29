# Rename this file as your tool name - avoid generic names (i.e shopping_tool, product_tools) 
# You may need seperate files for different tools 
# Build your tool here   




#  How to log in (needed by all 3 cart tools)
# The cart APIs change a real shopper's cart on the website, so each call must say whose cart it is.
# 1. Create a shopper account on {LARAVEL_PUBLIC_URL} (Register) - use a test account, not a personal one.
# 2. Call the token API below once with that email and password. It returns a token that only works for the cart
#    and expires after 24 hours (then call it again). Max 5 calls per minute.
# 3. Send the token in the header of every cart call:  "Authorization": f"Bearer {token}"
# Put the email and password in the root .env (e.g. CART_TEST_EMAIL, CART_TEST_PASSWORD), never in code.
#
# Token API
# Endpoint: POST {LARAVEL_API_URL}/api/ai/cart/token
#
# Parameters: Required   Description
# email:       Yes       Email of a shopper account
# password:    Yes       Password of that account
#
# response = requests.post(
#     f"{LARAVEL_API_URL}/api/ai/cart/token",
#     json={"email": os.getenv("CART_TEST_EMAIL"), "password": os.getenv("CART_TEST_PASSWORD")},
#     headers={"Accept": "application/json"},
#     timeout=10,
# )
# token = response.json()["token"]
#
# jsonResponse
# {
#   "success": true,
#   "token": "12|kQ7...",
#   "token_type": "Bearer",
#   "expires_at": "2026-11-30T22:36:45+00:00",
#   "user": {"id": 1186, "name": "Cart Test"}
# }
#
# Wrong email or password -> status 401:
# {"success": false, "error": "invalid_credentials", "message": "The email or password is wrong."}
#
# Any cart call without a valid token (missing or expired) -> status 401:
# {"message": "Unauthenticated."}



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
