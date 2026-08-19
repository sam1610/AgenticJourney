# Repository Layout Rules

- `lab-01-basic-agent/`: Single-turn agent with basic prompt.
- `lab-02-tools-dynamodb/`: Agent with DynamoDB read/write tools.
- `lab-03-memory-mcp/`: Memory persistence + SQLite/CRM MCP server connection.
- `lab-04-multi-agent-coordinator/`: Hierarchical Agents-as-Tools coordinator.
- `lab-05-full-streamlit-app/`: Integrated Streamlit chat UI running the multi-agent system.
- Every lab folder must contain a standalone `agent_logic.py`, `README.md`, and test instructions using `uv run agentcore dev`.