# Build your tool here   

import json
import os
from typing import Any, Dict, Optional  # noqa: F401, UP035

import requests
from dotenv import find_dotenv, load_dotenv
from langchain.tools import tool

load_dotenv(find_dotenv())

@tool
def retrieve_product_info(product_id:     Optional[int] = None,  # noqa: UP045
                          product_name:   Optional[str] = None) -> dict[str, Any]:  # noqa: UP045


    """
    Purpose:
    This tool retrieves product information from the store's product 
    catalog using either the product's ID or product's name.

    Use this tool to identify a product and its current price when a user
    requests for a price match or further discount before searching competing
    retailers.

    Args:
    product_id: This is the unique identifier within the store's database
                Use it when it is exactly known.
    product_name: This is the product's name.
                Use the full product name when available.

    Returns:
        A dictionary containing the retrieval status and
        relevant product information. Possible statuses include:

        - product_found: An exact product has been found in the store's database.
        - list_of_products: Multiple products or non-exact matches require
          product identification by the customer.
        - clarification_request: No matching product was found.
        - out_of_stock: The exact product is unavailable.
        - invalid_input: Neither product ID nor name was provided.
        - invalid_API: The API URL is not configured.
        - http_error: The server returned an HTTP error.
        - api_error: The retrieval operation failed.
      
    Notes:
    - At least one argument must be provided.
    - Product ID takes precedence if both arguments are provided.
    - A search returns up to five matching products.
    - Only report the products and product information that are returned
      by the API.
    - Do not invent or make up assumptions about product information.
    - Only use this tool to retreive product information for price-match-related actions.
    - Do not use this tool for any action beyond it's scope
    """
    
    if product_id is None and product_name is None:
        return {
                "status": "invalid_input",
                "message": "Please provide either the product ID or name."
            }

    # Loading the API key from .env for ecommerce website.
    api_key = os.getenv("LARAVEL_API_URL")

    if not api_key:
        return {
                "status": "invalid_API",
                "message":  "Please provide a valid LARAVEL_API_URL in the .env."}

    #Actual URL
    url = f"{api_key.rstrip('/')}/api/ai/products/details"

    headers = {
        "Accept": "application/json",
    }

    #Parameter definition
    params = {"limit": 5}

    #This completes the search using either product_id or product's name.
    if product_id is not None:
        params["product_id"] = product_id
    else:
        params["name"] = product_name

    try:
        response = requests.get(
            url,
            headers=headers,
            params = params,
            timeout=10
        )

        if not response.ok:
            return {
                    "status": "http_error",
                    "status_code": response.status_code,
                    "error": "Failed to retrieve product information",
                }
                
        data = response.json()

        #This checks if search was able to be completed.
        if not data["success"]:
            return {
                "status": "api_error",
                "message": "Product retrieval was unsuccessful."
            }

        #The case is for when search was successful but no product was found.
        if not data["found"] or not data["data"]:
            return {"status": "clarification_request",
                    "message": "Product could not be found. You can try repeating search with more specific parameters."}
       
        #These are the details needed from search.
        products = [
            {
                "product_id": product["product_id"],
                "name": product["name"],
                "brand": product.get("brand"),
                "price": product.get("current_price"),
                "image": product.get("image_url"),
                "url":   product.get("url")
            }
            for product in data["data"]
        ]

        #This provides user with a list of items when the search returns more than one matching items.
        if data.get("match_type") != "exact" or len(products) > 1:
            return {"status": "list_of_products",
                    "message": "Please select your intended option from the following options:",
                    "products": products}
                            
        #This prevents a price-match from being discussed when a product is unavailabe as price might change between availability.
        if data["data"][0]["in_stock"] is False:
            return {"status": "out_of_stock",
                    "message": "We currenty do not have this product in stock. Please try again soon."}

        #If the product is found, the details specified earlier should be returned.
        return {"status": "product_found",
                "product": products[0]}


    except (requests.RequestException, ValueError) as Error:
        return {"status": "api_error", 
                "error": f"Could not complete API request: {Error}"}

#For local testing purposes
if __name__ == "__main__":
    result = retrieve_product_info.invoke({
        "product_name": "Samsung Galaxy Watch 6"
    })

    print(json.dumps(result, indent=2))
        
    
