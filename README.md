# Agentic E-Commerce: An Intelligent Shopping System With Multi-Agent Orchestration


## 0. REQUIREMENTS:

- Conda installed (Miniconda or Anaconda, Link: https://www.anaconda.com/download) for python packages manage (You can use other if you wish, but below is tutorial for Conda)
- Visual Sudio Code 

## 1. GET THE PROJECT:

Clone or download the repository as a ZIP, extract it, and open the extracted project folder in VS Code. The project folder should contain `environment.yml` and `.env.example`

## 2. CREATE CONDA ENVIRONMENT:
Now you should be inside the project, open the terminal inside VSCode and run below commands. Note: You will see the word "base" in the first word of the first line in terminal

```bash
conda env create -f environment.yml
```
This command do 2 things: 
1. Create an environment in Conda system, this enviroment will store all the necessary packages that used for this repos only
2. Download all the packages from environment.yml into that environment


```bash
conda activate cmpsc-441-group-project
```
You need to activate the environment that you just created to run all the files (i.e: layer_0,your agent file,....). Note: After activate, You should see the phrase "cmpsc-441-group-project" instead "base" in the first line in terminal, that means the environment that you just created is actually activated.


## 3. ACHIEVE MODEL: 
As mentioned there are 3 ways to achieve LLM: 

### Cloud Model:
- No need to download the model
- No need to host the model
- Achieve super intelligent LLM 
- Achieve super fast response time from LLM

=> But pay moneys for number of tokens used (words that you send to LLM)

### Local Model on your computer
- Need to DOWNLOAD the model 
- Need to HOST the model
 
=> But don't have to spend any money  

### Local Model On SunLab 
- Need to DOWNLOAD the model on SunLab computer 
- Need to HOST the model on SunLab computer
- Open and maintain ssh tunnel so your computer can communicate with Sun Lab computer  

## 4. SET UP FOR LOCAL MODEL ON YOUR COMPUTER (SKIP IF YOU USE CLOUD MODEL):

### Ollama is a software that help you to DOWNLOAD, manage and HOST model (LLM).  

1. Visit [ollama.com/download](https://ollama.com/download) and download the software
2. Open the Ollama app and leave it running
3. Go back to Terminal that you openned with environment activated, download the models by the scripts below (read step 4 before you run the scripts)

   ```bash
   ollama pull qwen3:8b
   ```

4. I tested 2 local models:  

   ### qwen3:1.7b 
   - Parameters: 1.7 billion 
   - Storage: 1.4GB 
   - Response time: ~ 30s 
   - The correctness: ~40% (likely to make up the answer - HALLUCINATION )
   ### qwen3:8b 
   - Parameters: 8 billion 
   - Storage: 5.2 GB 
   - Response time: ~ 35s
   - The correctness: 60% - 70% (likely to make up the answer - HALLUCINATION )

   Correctness is the accuracy of the agent's response and user/developer expectations. It is NOT the accuracy of the information in the agent's response, because this information is outside the knowledge of the AGENT (i.e., from a database, the Internet, etc.).

   For example, I (developer) want the response from the agent to be line by line, but it puts everything on a single line

You may select any models you like on Ollama website, but read the description to see whether model be ABLE TO CALL TOOLS (with tools tag), if model cannot call tools, you cannot use to build agent!
You may need to consider these criteria when selecting local model: 
   - Be able to understand user query 
   - Be able to call the tool
   - Be able to call the RIGHT tools based on user query
   - Be able to extract the CORRECT parameters from user query 
   - Be able to pass those parameters into tools  
   
Model qwen3:8b can do pretty well of all above criteria, but again choice is yours



5. Confirm the models are available:


   ```bash
   ollama list
   ```

If the `ollama` command is not found, finish installing the Ollama app, open it, and restart Terminal.



## 5. SET UP FOR CLOUD MODEL (SKIP IF YOU USE LOCAL MODEL):  
For the sake of clarity, I decided that you will not give me any money for cloud model, instead you will sign up an account with your favourite provider and obtain their api key, then pay credits by yourself. 
1. Choose any cloud model providers you prefer (OpenAI, Google, Anthropic....) - I have been using OpenAI 
2. If you like OpenAI go to https://platform.openai.com/
3. Create an account and then click on "API keys" on left sidebar, then create secret key
4. They should ask you to save the key, you just need to copy that and paste into .env file  
next to OPENAI_API_KEY. (i.e: OPENAI_API_KEY = sk_sadasd123123_asdasfqewe_dasd123123_asdasdscx) 
5. The other providers are similar.  
6. I tested 2 cloud GPT models: 
   ### GPT 5.5 
   - Parameters: 7~10 Trillion 
   - Response Time: ~ 8s-9s 
   - Cost: ~ $0.03-$0.05
   - The correctness: ~ 99%-100%. 
   ### GPT 5.4-mini 
   - Parameters: Between 1T and 7T 
   - Response Time: ~ 4s-5s 
   - Cost: ~ $0.004-$0.01
   - The correctness: ~ 96% - 100%



## 6. SET UP FOR LANGSMITH: 
Langsmith is a website that allow you to keep track of number of tokens, money cost, time response, agent internal thoughts for each conversation and so many other helpful features. 
When you put the decorator @tool on the top of function, Langsmith will automatically keep track of this tool and other things. 

1. Go to https://smith.langchain.com/ 
2. Create an account
3. Click on "tracing" on left side bar, select connect agent and name your agent 
4. Click on generate api key, in the box configuration environment, switch to tab .env, copy everything
and paste into .env below LangSmith. 
5. Now whenever you talk with agent, you will see everything is traced in "tracing"


## 7. READ NECESSARY FILES: 
1. layer_0.py: basic things about Langchain 
2. shopping_agent.py, product_tools.py: How I implemented agent for the current website 
3. Other files are optional if you are interested in Agentic RAG (or your tools need RAG) and LangChain ecosystem 

## 8. START BUILDING AGENT AND TOOL: 
1. Each of us should come up with two tools and one agent to test whether your agent can choose the right tool and pass the correct parameters. Ideally, both tools should handle related tasks - for example, two user-related tools or two product-related tools. 
2. BEFORE JUMPING TO CODE, let me know what specific tool you will build, including input, output and detail description of the tool so I can provide you website api. 

## 9. REFERENCE: 
1. You can visit the website to come up with interesting tools: https://demo.fashion-shop.uk/ 


## 10. WEBSITE API INSTRUCTIONS:
All API instructions written for each person so far. They were first given in each person's tools folder.
LARAVEL_API_URL and LARAVEL_PUBLIC_URL come from the root .env.

### 10.1 Arjun (arjun_agent) - Product Availability API
```python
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
```

### 10.2 Blake (blake_agent) - How to log in + Get Cart API
```python
#  How to log in (needed by all 3 cart tools)
# The cart APIs change a real shopper's cart on the website, so each call must say whose cart it is.
# You get a cart token once with Postman, save it in the root .env, and every cart call reads it from there.
# The token only works for the cart and expires after 7 days (then get a new one the same way).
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
```

### 10.3 Blake (blake_agent) - Add To Cart API
```python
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
```

### 10.4 Blake (blake_agent) - Remove From Cart API
```python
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
```

### 10.5 Jessica (jessica_agent) - Product Details API
```python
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
```

### 10.6 Arjun (arjun_agent) - Product Restock API
```python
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
```
