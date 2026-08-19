# =============================================================================
# LAB 1-2: The Front-Desk Customer Support Agent
# Objective: Understand the Agent loop, system prompting, and basic invocation.
# =============================================================================

# 1. Import the core Agent class from the Strands SDK.
# The SDK abstracts away the complex API calls to AWS Bedrock, 
# allowing us to focus entirely on the agent's behavior and logic.
from strands import Agent

# 2. Initialize the Agent with a System Prompt.
# The system prompt is the "brain" and "guardrail" of the agent. 
# It defines the agent's identity, tone, and operational boundaries.
support_agent = Agent(
    system_prompt="""You are a warm, helpful, and concise customer support agent for Apex Retail. 
    Greet the customer politely. 
    Assist strictly with general retail inquiries like return policies, shipping times, and store hours. 
    If a customer asks about topics outside of retail support, politely decline to answer."""
)

# 3. Standard execution block.
# This ensures the code only runs when this script is executed directly from the terminal.
if __name__ == "__main__":
    print("🤖 Apex Retail Support Agent Initialized")
    print("Type 'exit' or 'quit' to end the session.\n")
    print("-" * 50)
    
    # 4. Create an interactive chat loop.
    # This allows the trainee to test multiple queries without restarting the script.
    while True:
        # Capture text input directly from the terminal prompt
        user_input = input("\nCustomer: ")
        
        # Define the exit condition so the trainee can close the loop cleanly
        if user_input.lower() in ['exit', 'quit']:
            print("Ending session. Goodbye!")
            break
            
        # 5. Invoke the agent.
        # Passing the user's string into `support_agent()` triggers the LLM.
        # Note: In this foundational lab, the agent is stateless (it has no memory of the previous turn).
        print("Agent is typing...")
        
        # The agent processes the input and returns a string response
        response = support_agent(user_input)
        
        # Display the result to the user
        print(f"Agent: {response}")