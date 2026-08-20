import os
import logging
from mcp.client.stdio import stdio_client, StdioServerParameters
from mcp.client.streamable_http import streamablehttp_client
from strands.tools.mcp.mcp_client import MCPClient

logger = logging.getLogger(__name__)

def get_streamable_http_mcp_client() -> MCPClient:
    """
    Returns an MCP Client configured to run our local DynamoDB server.
    """
    # 1. Define how to launch the sibling DynamoDB MCP server
    server_params = StdioServerParameters(
        command="uv",
        args=["run", "../DynamoDbMcp/main.py"],
        env=os.environ.copy()
    )
    
    # 2. Wrap the stdio_client in the Strands MCPClient
    return MCPClient(lambda: stdio_client(server_params))
