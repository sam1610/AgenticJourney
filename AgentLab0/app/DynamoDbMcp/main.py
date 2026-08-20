from mcp.server.fastmcp import FastMCP
import boto3

# Initialize the MCP Server
mcp = FastMCP("ApexRetail_DynamoDB_Service")

# Connect natively to AWS DynamoDB
dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
table = dynamodb.Table('CustomerOrders')

# Notice we use @mcp.tool() here, NOT the Strands @tool
@mcp.tool()
def get_live_order_status(order_id: str) -> str:
    """Fetch the real-time shipping status for a specific order ID from DynamoDB."""
    try:
        response = table.get_item(Key={'order_id': order_id})
        if 'Item' in response:
            return f"Order {order_id} is currently {response['Item']['status']}."
        return f"Order {order_id} not found in the live database."
    except Exception as e:
        return f"Error accessing database: {str(e)}"

if __name__ == "__main__":
    mcp.run()