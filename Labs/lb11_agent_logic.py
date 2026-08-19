# =============================================================================
# LAB 1-1: The Front-Desk Customer Support Agent
# Objective:
# - Create a simple AI agent using the Agent class
# - Implement basic conversation flow
# - Test the agent's ability to respond to queries  
# =============================================================================from strands import Agent

support_agent = Agent(
    system_prompt="You are a warm, helpful customer support agent for Apex Retail. Greet the customer and assist with general inquiries."
)

if __name__ == "__main__":
    print(support_agent("Hello! I'd like to know your return window policy."))