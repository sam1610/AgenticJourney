# =============================================================================
# LAB 3: Session Management & Conversational Memory
# Objective: Enable the agent to remember context across multiple turns.
# =============================================================================

import boto3
from strands import Agent, tool
# 1. Import the Session Manager from Strands
from strands.session.file_session_manager import FileSessionManager

dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
orders_table = dynamodb.Table('CustomerOrders')

@tool
def get_order_status(order_id: str) -> str:
    """Fetch the current shipping status for a specific order ID."""
    response = orders_table.get_item(Key={'order_id': order_id})
    if 'Item' in response:
        return f"Status for {order_id}: {response['Item']['status']}"
    return f"Order {order_id} not found."

@tool
def process_return(order_id: str) -> str:
    """Initiate a return process for an order ID."""
    response = orders_table.get_item(Key={'order_id': order_id})
    if 'Item' in response and response['Item'].get('eligible'):
        orders_table.update_item(
            Key={'order_id': order_id},
            UpdateExpression="SET #s = :val",
            ExpressionAttributeNames={'#s': 'status'},
            ExpressionAttributeValues={':val': 'PENDING_RETURN'}
        )
        return f"Success. {order_id} is marked for return."
    return f"{order_id} is not eligible for a return."

# 2. Initialize the Session Manager
# We give it a unique session_id (e.g., simulating a logged-in user's session).
# This will automatically save the conversation history to a local file.
session_manager = FileSessionManager(session_id="customer-session-123")

# 3. Attach the Session Manager to the Agent
support_agent = Agent(
    system_prompt="""You are a customer support agent for Apex Retail. 
    Use your tools to check orders and process returns.""",
    tools=[get_order_status, process_return],
    session_manager=session_manager # <--- The memory gets attached here
)

if __name__ == "__main__":
    print("🤖 Apex Retail Stateful Agent Initialized")
    while True:
        user_input = input("\nCustomer: ")
        if user_input.lower() in ['exit', 'quit']:
            break
            
        print("Agent is thinking...")
        # The session_manager automatically injects previous messages before this runs,
        # and automatically saves the new response after it finishes.
        response = support_agent(user_input)
        print(f"Agent: {response}")