"""Tool-using agent with LangChain and a local Ollama model.

Needs Ollama running, and a downloaded model that supports tool calling.
Set its name first, for example:  export OLLAMA_MODEL=llama3.1
"""
import os

from langchain.agents import create_agent
from langchain.tools import tool

ORDERS = {"A100": "Delivery on 12 January", "A101": "Packed, not shipped yet"}


@tool
def get_order_status(order_id: str) -> str:
    """Return the delivery status for one order ID, such as A100."""
    return ORDERS.get(order_id.strip().upper(), "Order not found")


def build_agent(model):
    return create_agent(
        model=model,
        tools=[get_order_status],
        system_prompt="Help customers with orders. Never guess a delivery date.",
    )


if __name__ == "__main__":
    from langchain_ollama import ChatOllama

    agent = build_agent(ChatOllama(model=os.environ["OLLAMA_MODEL"], temperature=0))
    result = agent.invoke(
        {"messages": [{"role": "user", "content": "When will order A100 arrive?"}]},
        {"recursion_limit": 10},  # stops an endless loop
    )
    print(result["messages"][-1].content)
