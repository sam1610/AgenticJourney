# Technology Stack Constraints

- **Language & Runtime:** Python 3.10+
- **Package & Runtime Manager:** Astral `uv` (`uv run`, `uv venv`, `uv pip`)
- **Agent Framework:** AWS Strands SDK (`from strands import Agent, tool`)
- **Dev & Observability CLI:** `agentcore` (`uv run agentcore dev`)
- **Data & Cloud Services:** AWS Boto3 (Amazon DynamoDB for state/orders)
- **Protocol:** Model Context Protocol (MCP) for enterprise context
- **User Interface:** Streamlit (`app.py`)
- **Strict Rule:** Use native AWS services and open standards only; exclude third-party SaaS workflow tools.