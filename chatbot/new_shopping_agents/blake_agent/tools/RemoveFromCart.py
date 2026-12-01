import os
import json
from pathlib import Path
from typing import Optional

import requests
from dotenv import load_dotenv
from langchain.tools import tool


# Load .env file
PROJECT_ROOT = Path(__file__).resolve().parents[4]
load_dotenv(PROJECT_ROOT / ".env")


@tool
def remove_from_cart(
    cart_item_id: int,
    quantity: Optional[int] = None
) -> str:
    """
    Remove a product or reduce its quantity in the current shopper's cart.

    This tool sends a DELETE request to the store's cart API to modify
    an existing item in the authenticated user's shopping cart.

    ITEM IDENTIFICATION:
    - The cart_item_id parameter identifies the specific item
      in the shopper's cart.
    - Use the cart_item_id returned by the get_user_cart tool.
    - Do not use product_id in place of cart_item_id.
    - Different variants of the same product may have different
      cart_item_id values.
    - If the cart_item_id is unknown, retrieve the cart first
      using get_user_cart.
    - Make sure the selected item matches what the shopper wants
      to remove.

    QUANTITY:
    - The quantity parameter specifies how many units to remove.
    - If quantity is provided, that number of units is subtracted
      from the item's current quantity.
    - If quantity is not provided, the entire cart item is removed.
    - If the requested quantity is equal to or greater than the
      current quantity, the entire cart item is removed.
    - If the shopper wants to remove only some units, provide
      the exact number they requested.
    - Do not guess how many units the shopper wants removed.

    API RESPONSE:
    - A successful response indicates whether the item was removed
      completely or whether its quantity was reduced.
    - The response may include the updated item information
      and updated cart totals.
    - If the cart_item_id does not exist in the shopper's cart,
      the API returns an item_not_found error.
    - If the API returns an error, explain the error to the shopper.

    IMPORTANT:
    - Only remove items that the shopper has requested.
    - Do not remove an entire item when the shopper only wants
      to reduce its quantity.
    - Do not claim an item was removed unless the API confirms
      the operation was successful.
    - Use the API response as the source of truth for the
      updated cart.
    """

    # Get API settings from .env
    api_url = os.getenv("LARAVEL_API_URL")
    token = os.getenv("CART_API_TOKEN")

    if not api_url:
        return "Error: LARAVEL_API_URL is missing from .env."

    if not token:
        return "Error: CART_API_TOKEN is missing from .env."

    # Set up the API request
    url = f"{api_url.rstrip('/')}/api/ai/cart/items/{cart_item_id}"

    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {token}"
    }

    # Add quantity only when one was provided
    params = {}

    if quantity is not None:
        params["quantity"] = quantity

    try:
        response = requests.delete(
            url,
            headers=headers,
            params=params,
            timeout=10
        )

        data = response.json()

        if not response.ok:
            return (
                f"Could not remove item from cart "
                f"({response.status_code}): {json.dumps(data, indent=2)}"
            )

        return json.dumps(data, indent=2)

    except requests.exceptions.RequestException as error:
        return f"Error connecting to the cart API: {error}"

    except ValueError:
        return "Error: The cart API returned an invalid JSON response."

