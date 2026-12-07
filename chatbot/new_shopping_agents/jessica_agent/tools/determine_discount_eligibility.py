# Build your tool here   

from typing import Any, Dict, Optional  # noqa: F401, UP035

from dotenv import find_dotenv, load_dotenv
from langchain.tools import tool

load_dotenv(find_dotenv())

@tool
def determine_discount_eligibility(product_price:   float,
                                   retailer_price:  float) -> dict[str, Any]:  

    """
    Purpose:
    This tool calculate the discounted price of a product.
    Use this tool to compare pricing information from a competing retailer 
    against the product price and calculate the discount.

    Args:
        product_price: This is the product's current price within the store's database.
                    
        retailer_price: This is the product's price rendered 
                    by competing retailers.
    
        Returns:
            A dictionary containing the price reduction information, including:
                - original_price: This is the product's price in the store's database.
                - percentage_discount: This is the discount in percentage of the original price.
                - discount_amount: This is the actual discount dollar amount.
                - final_price: This is the final price customer is to pay should they acccept the discount.
    
    Note:
        - Both parameters must be provided
        - The maximum discount allowed is 5%
        - Use this too exclusive for the purpose that has been defined
        - Do not use this tool for any other mathematical operations
        - Only use the information provided in the parameters
        - Do not assume or invent product price or retailer's price

    """

    #This calculates the discount in percentage
    percentage_discount = ((product_price - retailer_price) / product_price) * 100

    #Maximum discount policy: Maximum allowable discount is 5%
    if percentage_discount > 5:
        discount_amount = 0.05 * product_price
        return {
        "original_price": product_price,
        "percentage_discount": "5%",
        "discount_amount": round(discount_amount, 2),
        "final_price": round(product_price - discount_amount, 2)
    }

    #This calculates the discount amount in literal dollar amount
    discount_amount = (percentage_discount/100) * product_price
    return {
        "original_price": product_price,
        "percentage_discount": percentage_discount,
        "discount_amount": round(discount_amount, 2),
        "final_price": round(product_price - discount_amount, 2)
    }


   
        
        



