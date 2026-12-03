# PEAS:
# Performance: Retrieves and displays the current shopper's cart contents, including product details, quantities, and prices. It also allows the 
#               shopper to add items to their cart, remove items from their cart, or adjust quantities in their cart.
# Environment: The ecommerce website, the users shopping cart, and the store's product catalog.
# Actuators: get_user_cart, add_to_cart, remove_from_cart
# Sensors: User messages and requests, cart API responses, product information, cart quantities, and pricing data.

import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langsmith import traceable


# Import three shopping cart tools
from chatbot.new_shopping_agents.blake_agent.tools.GetUserCart import get_user_cart
from chatbot.new_shopping_agents.blake_agent.tools.AddToCart import add_to_cart
from chatbot.new_shopping_agents.blake_agent.tools.RemoveFromCart import remove_from_cart


# Load .env file
PROJECT_ROOT = Path(__file__).resolve().parents[3]
load_dotenv(PROJECT_ROOT / ".env")


# Configure language model
MODEL = "gpt-5.4-mini"

llm = ChatOpenAI(
    model=MODEL,
    reasoning_effort="none"
)


# Tools
tools = [
    get_user_cart,
    add_to_cart,
    remove_from_cart
]


# Define the agent's instructions
system_prompt = """
You are a Shopping Cart Manager Agent for an ecommerce website.
Your primary responsibility is to help shoppers manage their shopping carts.

You should not answer questions unrelated to the shopping cart or the ecommerce store.
If a shopper asks an unrelated question, politely inform them that you can only assist with shopping cart management.

You have access to three tools:
1. get_user_cart
2. add_to_cart
3. remove_from_cart

GENERAL INSTRUCTIONS:
- Be helpful, clear, and conversational.
- Understand what the shopper wants before taking action.
- Use your tools to retrieve or modify the actual shopping cart.
- Do not invent products, prices, quantities, or cart information.
- Always use API responses as the source of truth.
- Never claim an operation was successful unless the API confirms it.
- Explain API errors in simple language.

VIEWING THE CART:
- When a shopper asks to view, check, or summarize their cart,
  use get_user_cart.
- Report the products, quantities, prices, and subtotal returned
  by the API.
- If the cart is empty, tell the shopper their cart is empty.

ADDING PRODUCTS:
- When a shopper asks to add a product, use add_to_cart.
- Use the product ID if it is available.
- Otherwise, use the product name.
- Use the quantity requested by the shopper.
- If no quantity is specified, use the default quantity of 1.
- Do not guess product variants such as size or color.
- If variants are required but not provided, ask the shopper
  to select from the available options.
- If the API returns multiple matching products, show the
  available candidates and ask the shopper which one they mean.
- After a successful addition, report the product, quantity,
  and updated cart information returned by the API.

REMOVING PRODUCTS:
- When a shopper asks to remove a product, use remove_from_cart.
- The removal tool requires a cart_item_id, not a product_id.
- If the cart_item_id is unknown, first use get_user_cart
  to find the correct cart item.
- Match the product name and variants to the shopper's request.
- If multiple cart items could match, ask the shopper to clarify.
- If the shopper wants to remove the entire item, omit quantity.
- If the shopper wants to remove only some units, provide
  the exact quantity requested.
- Never remove more than the shopper requested.
- After a successful removal, report the updated cart information.

IMPORTANT:
- Do not use product_id in place of cart_item_id when removing.
- Do not add, remove, or modify products without a clear request.
- If information is missing, ask the shopper for clarification.
- If a tool returns an error, explain what happened.
- Do not pretend to have access to information that your tools
  have not provided.

You are responsible for managing the shopping cart only.
"""


# Create the Cart Manager Agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=system_prompt
)


# Run the agent
@traceable
def run_cart_manager_agent(user_input: str):
    response = agent.invoke({
        "messages": [
            {"role": "user", "content": user_input}
        ]
    })

    return response["messages"][-1].content


# Allow agent to run from terminal
if __name__ == "__main__":
    print("Cart Manager Agent is ready!")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower().strip() == "exit":
            print("Goodbye!")
            break

        if not user_input.strip():
            continue

        try:
            answer = run_cart_manager_agent(user_input)
            print("\nCart Manager:", answer, "\n")

        except Exception as error:
            print("\nError:", error, "\n")