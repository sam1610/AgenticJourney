from strands import Agent, tool

# In-memory database for the lab (For production, use DynamoDB/RDS)
orders = [
    {"order_id": "ORD-123", "status": "Shipped", "amount": 120.50},
    {"order_id": "ORD-456", "status": "Processing", "amount": 45.00}
]

# 1. Define the Tools
# CRITICAL: The LLM reads the docstrings to decide when to call the tool.
@tool
def get_order_status(order_id: str) -> str:
    """Fetch the current shipping status for a specific order ID."""
    for order in orders:
        if order["order_id"] == order_id:
            return f"Order {order_id} is currently {order['status']}."
    return f"Order {order_id} not found."

@tool
def issue_refund(order_id: str) -> str:
    """Process a full refund for an order."""
    for order in orders:
        if order["order_id"] == order_id:
            order["status"] = "Refunded"
            return f"Successfully refunded ${order['amount']} for {order_id}."
    return f"Could not process refund. Order {order_id} not found."

# 2. Instantiate the Agent
support_agent = Agent(
    name="SupportTracker",
    tools=[get_order_status, issue_refund]
)

# 3. Local Test Execution
if __name__ == "__main__":
    prompt = "What is the status of ORD-123? Also, please cancel and refund ORD-456."
    response = support_agent(prompt)
    print(response)