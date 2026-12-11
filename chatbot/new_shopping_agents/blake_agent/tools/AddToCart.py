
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
    Add a product to the current shopper's shopping cart.

    This tool sends a request to the store's cart API to add a product
    to the authenticated user's shopping cart.

    PRODUCT IDENTIFICATION:
    - You must provide either a product_id or a product name.
    - Use product_id when the exact product ID is known.
    - Otherwise, provide the product's name.
    - Do not provide both product_id and name.
    - Product names should match the name used by the store.
    - If multiple products match the provided name, the API will
      return possible matches instead of adding an uncertain product.

    QUANTITY:
    - The quantity parameter specifies how many units to add.
    - If no quantity is provided, the default is 1.
    - Quantity must be between 1 and 100.
    - The requested quantity cannot exceed the available stock.
    - If there is insufficient stock, the API will return an error
      indicating how many units are available.

    PRODUCT VARIANTS:
    - Some products require additional options called variants.
    - Common variants include color and size.
    - Variants must be provided as a dictionary.
    - Example: {"color": "Blue", "size": "M: 46kg-55kg"}
    - Variant values should match the options offered by the store.
    - Variant matching is case-insensitive.
    - If a product requires variants and they are missing or invalid,
      the API will return the available variant options.
    - Do not guess missing variant selections. Ask the shopper
      to choose from the available options.

    API RESPONSE:
    - A successful request returns the added cart item and updated
      cart information.
    - The response includes product information, quantity, pricing,
      and cart totals.
    - If the product cannot be found, is unavailable, or has
      insufficient stock, the API returns an error.
    - If the product name matches multiple products, the API returns
      candidate products so the shopper can clarify which one they want.

    IMPORTANT:
    - Only report that a product was added after receiving a
      successful response from the API.
    - If the API returns an error, explain the error to the shopper.
    - Never claim an item was added if the request failed.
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
