from google.adk.agents import Agent

root_agent = Agent(
    name="greeting_agent",
    model="gemma-3-27b-it",
    description="Greeting Agent",
    instruction="""
        You are a helpful assistant that greets the user.
        Ask for the user's name and greet them by name.
    """,
)
