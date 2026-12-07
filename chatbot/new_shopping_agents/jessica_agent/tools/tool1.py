# Rename this file as your tool name - avoid generic names (i.e shopping_tool, product_tools) 
# You may need seperate files for different tools 
# Build your tool here   




#  API endpoint
# Product Details API - Returns a product's full name, brand, category, prices, stock and image, looked up by id or name.
# Use it to get what you need before searching other retailers (e.g. name + brand for the Tavily query, current_price to compare).
# Endpoint: GET {LARAVEL_API_URL}/api/ai/products/details



# Parameters:  Required                  Description
# product_id:  Yes, if no name           Product id (e.g. from the product search or availability API). Returns that one product.
# name:        Yes, if no product_id     Product name, 2-255 characters. An exact name is matched first; otherwise similar names are
#                                        returned (spelling mistakes and plurals are tolerated, every word must match).
# limit:       No                        Maximum number of results for a name search, 1-20 (default 5).

# See two examples below:
#
# params = {"name": "Apple MacBook Air M2 Laptop"}
# response = requests.get(
#     f"{LARAVEL_API_URL}/api/ai/products/details",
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
#   "query": {"name": "Apple MacBook Air M2 Laptop", "limit": 5},
#   "found": true,
#   "match_type": "exact",
#   "count": 1,
#   "data": [{
#     "product_id": 257,
#     "name": "Apple MacBook Air M2 Laptop",
#     "brand": "Apple",
#     "category": "Computers & Accessories",
#     "subcategory": "Laptops",
#     "sku": "APL-LPT-084",
#     "price": 1099,
#     "offer_price": 1019,
#     "is_on_sale": false,
#     "current_price": 1099,
#     "qty": 50,
#     "in_stock": true,
#     "image_url": "https://.../uploads/..._Apple%20MacBook%20Air%20M2%20Laptop.jpg",
#     "url": "https://.../product?product=apple-macbook-air-m2-laptop"
#   }]
# }

# - current_price: the price the customer pays now (offer_price only when a sale is active).
# - sku: our own internal code, not a manufacturer model number, so don't search other retailers with it.
# - image_url: full link to the product photo. url: the product page on our website.
# - found: false if nothing matches (data is then empty), e.g. a wrong product_id or an unknown name.



# params = {"name": "Samsung Galaxy Watch 6", "limit": 3}
# response = requests.get(
#     f"{LARAVEL_API_URL}/api/ai/products/details",
#     params=params,
#     headers={"Accept": "application/json"},
#     timeout=10,
# )
# jsonResponse = response.json()
#
# jsonResponse
# {
#   "success": true,
#   "query": {"name": "Samsung Galaxy Watch 6", "limit": 3},
#   "found": true,
#   "match_type": "partial",
#   "count": 3,
#   "data": [
#     {"product_id": 57, "name": "Samsung Galaxy Watch 6 Smart Watch", "brand": "Samsung", "current_price": 299, ...},
#     {"product_id": 216, "name": "Samsung Galaxy Watch 6 Smartwatch", "brand": "Samsung", "current_price": 329, ...},
#     {"product_id": 217, "name": "Samsung Galaxy Watch 6 Classic Smartwatch", "brand": "Samsung", "current_price": 399, ...}
#   ]
# }

# - match_type: exact, partial (several or similar names, so ask the customer which one they mean, then call again
#   with its product_id) or none.
# - With product_id you always get one product (or none), so prefer product_id once you know it.
