#!/bin/bash
TABLE_NAME="CustomerOrders"

echo "=== Listing All Tables ==="
aws dynamodb list-tables

echo -e "\n=== Scanning Table: $TABLE_NAME ==="
aws dynamodb scan --table-name "$TABLE_NAME" --max-items 10