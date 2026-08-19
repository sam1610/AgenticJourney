# =============================================================================
# LAB 2-1: Tool Calling with DynamoDB
# Objective: Empower the agent to perform actions on AWS infrastructure.
# =============================================================================

import boto3
from strands import Agent, tool

# 1. Connect to our data layer
# We establish a connection to the DynamoDB table created by our seed script.
dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
orders_table = dynamodb.Table('CustomerOrders')

# 2. Define Tools using the @tool decorator
# The docstrings and type hints are CRITICAL here. The LLM reads the docstring 
# to understand *when* and *how* to use this specific Python function.

@tool
def get_order_status(order_id: str) -> str:
    """Fetch the current shipping status for a specific order ID."""
    print(f"\n[SYSTEM LOG] Executing DynamoDB Read for {order_id}...")
    response = orders_table.get_item(Key={'order_id': order_id})
    
    if 'Item' in response:
        return f"The status for {order_id} is: {response['Item']['status']}"
    return f"Sorry, I couldn't find order {order_id} in our database."

@tool
def process_return(order_id: str) -> str:
    """Initiate a return process for an order ID. Only do this if the customer asks to return an item."""
    print(f"\n[SYSTEM LOG] Executing DynamoDB Update for {order_id}...")
    # First, verify the item exists and is eligible
    response = orders_table.get_item(Key={'order_id': order_id})
    
    if 'Item' in response and response['Item'].get('eligible'):
        # Mutate the database state
        orders_table.update_item(
            Key={'order_id': order_id},
            UpdateExpression="SET #s = :val",
            ExpressionAttributeNames={'#s': 'status'},
            ExpressionAttributeValues={':val': 'PENDING_RETURN'}
        )
        return f"Success. {order_id} is now marked for return."
    return f"Unfortunately, {order_id} is not eligible for a return."

# 3. Initialize the Agent with Tools
# We pass our functions into the `tools` array. 
support_agent = Agent(
    system_prompt="""You are a customer support agent for Apex Retail. 
    You have access to tools to check order statuses and process returns. 
    Always ask for an order ID if the customer hasn't provided one.""",
    tools=[get_order_status, process_return] # <--- Attaching the tools here
)

# 4. Interactive Execution Loop
if __name__ == "__main__":
    print("🤖 Apex Retail Tool-Enabled Agent Initialized")
    while True:
        user_input = input("\nCustomer: ")
        if user_input.lower() in ['exit', 'quit']:
            break
            
        print("Agent is thinking...")
        # When invoked, the LLM may decide to pause, execute a tool, read the result, 
        # and then formulate its final string response to the user.
        response = support_agent(user_input)
        print(f"Agent: {response}")