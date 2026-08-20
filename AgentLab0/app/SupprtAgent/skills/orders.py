# app/SupprtAgent/skills/orders.py
from strands import tool

# The local mock database MUST stay so get_order_status can read it
orders_db = [
    {"order_id": "ORD-123", "status": "Shipped", "amount": 120.50},
    {"order_id": "ORD-456", "status": "Processing", "amount": 45.00}
]

@tool
def get_order_status(order_id: str) -> str:
    """Fetch the current shipping status from the LOCAL mock database."""
    for order in orders_db:
        if order["order_id"] == order_id:
            return f"Order {order_id} is currently {order['status']}."
    return f"Order {order_id} not found."

@tool
def calculate_order_total(items: list) -> float:
    """Calculate the total amount for a list of items."""
    total = sum(item.get("price", 0) * item.get("quantity", 0) for item in items)
    return round(total, 2)