#Build your tool here 

import json
import os
from typing import Any

from dotenv import find_dotenv, load_dotenv
from langchain.tools import tool
from tavily import TavilyClient

#This locates the .env file.
load_dotenv(find_dotenv())

@tool
def search_competing_retailers(
                                product_name: str,
                                brand: str = "" ) -> dict[str, Any]:  

    """
        Purpose:
        Use this tool to search the internet for the prices 
        offered by relevant competing retailers for a product.

        Use this tool to search for pricing information when a user
        requests for a price match or further discount.

        Args:
        product_name: This is the full name of the identified product.
        brand: This is the product's brand, if it is available.

        Returns:
        A dictionary containing the search status and
        relevant search results.

        Search results include:

        - title:    The title of the product found on the external website.
        - url:      The link to product's webpage on the site of the 
                    external retailer.
        - content:  The information provided extracted from the product's
                    webpage on the retailer's site.

        Possible statuses include:

        - invalid_API:         The API KEY is not configured.
        - no_results_found:    The search results were empty.
        - no_relevant_results: The search produced results however
                               none met the relevance score threshold.
        - search_success: The search was successful and produced valid results.

        Notes:
            - Use this tool exclusively for price-match-related queries
            - Do not search up any information outside of requested product information
            - A search returns up to five matching products.
    """

     
    #Loading the API key from .env for tavily web search.
    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:
        return {
            "status": "invalid_API",
            "message":  "Please provide a valid TAVILY_API_KEY in the .env."}

    
    

    try:
        #This defines acceptable search domains
        COMPETING_RETAILERS = [
            # General merchandise
            "amazon.com",
            "walmart.com",
            "target.com",
            "ebay.com",
            "costco.com",
            "samsclub.com",

            # Fashion
            "macys.com",
            "kohls.com",
            "nordstrom.com",
            "jcpenney.com",
            "zappos.com",
            "asos.com",
            "hm.com",
            "gap.com",


            # Food and grocery
            "kroger.com",
            "aldi.us",
            "giantfoodstores.com",
            "wegmans.com",
            "wholefoodsmarket.com",
            "safeway.com",
            "instacart.com",

            # Gaming
            "gamestop.com",
            "bestbuy.com",
            "playstation.com",
            "xbox.com",
            "nintendo.com",

            # Computers and accessories
            "newegg.com",
            "microcenter.com",
            "bhphotovideo.com",
            "adorama.com",
            "dell.com",
            "hp.com",
            "lenovo.com",
            "staples.com",
            "officedepot.com",

            # Phones and tablets
            "apple.com",
            "samsung.com",
            "store.google.com",
            "oneplus.com",
            "motorola.com",

            # Watches and smartwatches
            "jomashop.com",
            "watchstation.com",
            "fossil.com",
            "citizenwatch.com",
            "timex.com",
            "garmin.com",

            # Health and beauty
            "ulta.com",
            "sephora.com",
            "cvs.com",
            "walgreens.com",
            "iherb.com",
            "vitaminshoppe.com",
            "sallybeauty.com",

            # Toys and collectibles
            "lego.com",
            "hasbropulse.com",
            "funko.com",
            "bigbadtoystore.com",
            "entertainmentearth.com",
            "mattel.com",
            "toywiz.com"
        ]
        #This builds the Tavily client
        client = TavilyClient(api_key=api_key)
        query = (
                    f"{product_name} {brand or ''}price "
                    
        )
        #This builds the search
        data = client.search(
                query=query,
                max_results=5,
                search_depth="basic",
                topic="general",
                country="united states",
                include_domains=COMPETING_RETAILERS,
                include_raw_content=False,
                
            
            )  

        """ For testing purposes
        print("Query:", query)
        print("Number of results:", len(data["results"]))
        """


        if not data["results"]:
            return {"status": "no_results_found",
                    "message": "Search results were empty"}

        #Needed components of search results
        results = [{
                    "title": result["title"],
                    "url": result["url"],
                    "content": result["content"],
                    "score": result["score"]}
                for result in data["results"] 
                if result["score"] >= 0.3
        ]

        #A relevance threshold is needed to prioritize closest
        #matching records and reduce LLM's processing load and token usage
        if not results:
            return {
                "status": "no_relevant_results",
                "message": "No results met the relevance threshold."
            }

        return {
        "status": "search_success",
        "results": results}

    
    except Exception as Error:  # noqa: BLE001
        return {"status": "api_error", 
                "error": f"Could not complete API request: {Error}"}

#For local testing purposes
if __name__ == "__main__":
    result = search_competing_retailers.invoke({
        "product_name": "Nike Summer Cotton T-Shirt",
        "brand": ""
    })

    print(json.dumps(result, indent=4))