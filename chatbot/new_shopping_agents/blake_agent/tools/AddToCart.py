
# Build your tool here   
import os
import json
from pathlib import Path
from typing import Optional, Dict

import requests
from dotenv import load_dotenv
from langchain.tools import tool


# Load the project's root .env file
PROJECT_ROOT = Path(__file__).resolve().parents[4]
load_dotenv(PROJECT_ROOT / ".env")


@tool
def add_to_cart(
    product_id: Optional[int] = None,
    name: Optional[str] = None,
    quantity: int = 1,
    variants: Optional[Dict[str, str]] = None
) -> str:
    """
    Retrieve the current shopper's shopping cart and its contents.

    This tool sends a request to the store's cart API to retrieve
    the shopping cart belonging to the currently authenticated user.

    PURPOSE:
    - Use this tool when the shopper wants to view or check their cart.
    - Use this tool when the shopper asks what items are currently
      in their cart.
    - Use this tool when the shopper wants to know their cart total,
      item quantities, or product prices.
    - Use this tool before removing an item if the cart_item_id
      of that item is not already known.
    - Use this tool to verify cart contents after adding or removing
      products.

    CART INFORMATION:
    - The response includes the number of different cart items.
    - The response includes the total quantity of all products.
    - The response includes the cart subtotal.
    - The response includes a list of products currently in the cart.

    PRODUCT INFORMATION:
    Each cart item may include:
    - cart_item_id: The unique ID of the specific item in the cart.
    - product_id: The store's ID for the product.
    - name: The product's name.
    - variants: Selected product options, such as color or size.
    - quantity: The number of units of the product in the cart.
    - unit_price: The price of one unit, including applicable
      variant pricing.
    - line_total: The total price for that cart item.
    - in_stock_qty: The currently available stock quantity.
    - image_url: A link to the product image.
    - url: A link to the product's store page.

    IMPORTANT CART ITEM IDENTIFIERS:
    - cart_item_id identifies a specific row in the shopping cart.
    - product_id identifies the product in the store catalog.
    - These IDs are not interchangeable.
    - Use cart_item_id when removing an item from the cart.
    - A product may appear in multiple cart rows if it has
      different variants.

    EMPTY CART:
    - If the shopper's cart is empty, the API returns an empty
      items list and a count of zero.
    - Inform the shopper that their cart is empty.
    - Do not invent or assume that products are in the cart.

    API RESPONSE:
    - A successful response contains the cart contents and totals.
    - The response should be used as the source of truth for
      the shopper's current cart.
    - If the API returns an error, explain that the cart could
      not be retrieved.
    - If authentication fails, the cart token may have expired
      or may be invalid.

    IMPORTANT:
    - Only report products and prices that are actually returned
      by the API.
    - Do not make assumptions about cart contents.
    - Do not claim the cart was retrieved successfully if the
      API request failed.
    - Use the returned cart information when answering questions
      about the shopper's current cart.
    """

    # Make sure a product ID or name was provided
    if product_id is None and not name:
        return "Error: Please provide a product ID or product name."

    # Get API settings from .env
    api_url = os.getenv("LARAVEL_API_URL")
    token = os.getenv("CART_API_TOKEN")

    if not api_url:
        return "Error: LARAVEL_API_URL is missing from .env."

    if not token:
        return "Error: CART_API_TOKEN is missing from .env."

    # Set up the API request
    url = f"{api_url.rstrip('/')}/api/ai/cart/items"

    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {token}"
    }

    # Build the request body
    body = {
        "quantity": quantity
    }

    if product_id is not None:
        body["product_id"] = product_id
    else:
        body["name"] = name

    if variants:
        body["variants"] = variants

    try:
        response = requests.post(
            url,
            headers=headers,
            json=body,
            timeout=10
        )

        data = response.json()

        if not response.ok:
            return (
                f"Could not add product to cart "
                f"({response.status_code}): {json.dumps(data, indent=2)}"
            )

        return json.dumps(data, indent=2)

    except requests.exceptions.RequestException as error:
        return f"Error connecting to the cart API: {error}"

    except ValueError:
        return "Error: The cart API returned an invalid JSON response."

