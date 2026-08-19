# =============================================================================
# UTILITY: Seed DynamoDB Database for Lab 2
# Run this once: uv run seed_db.py
# =============================================================================
import boto3

# Initialize the DynamoDB resource using Boto3
dynamodb = boto3.resource('dynamodb', region_name='us-east-1')

print("Creating 'CustomerOrders' table...")
table = dynamodb.create_table(
    TableName='CustomerOrders',
    KeySchema=[{'AttributeName': 'order_id', 'KeyType': 'HASH'}],
    AttributeDefinitions=[{'AttributeName': 'order_id', 'AttributeType': 'S'}],
    BillingMode='PAY_PER_REQUEST'
)

# Wait for AWS to finish provisioning the table
table.wait_until_exists()

# Insert sample data for the trainees to interact with
table.put_item(Item={'order_id': 'ORD-101', 'status': 'Out for Delivery', 'eligible': True})
table.put_item(Item={'order_id': 'ORD-102', 'status': 'Delivered', 'eligible': False})

print("Database seeded successfully with test orders (ORD-101, ORD-102).")