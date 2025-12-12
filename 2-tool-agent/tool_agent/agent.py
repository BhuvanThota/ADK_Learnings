from google.adk.agents import Agent
from google.adk.tools import google_search
from datetime import datetime

def get_current_time() -> dict:
    """
        Get the current time in the format YYYY-MM-DD HH:MM:SS
    """ 
    return {
        "current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


root_agent = Agent(
    name="tool_agent",
    model="gemma-3-1b-it",
    # model="gemini-2.5-flash-lite",
    description="A helpful assistant for user questions. give me short answers.",
    instruction="""
    Answer user questions to the best of your knowledge &
    also use the following tools:
    - get_current_time
    """,
    tools=[get_current_time],
    # tools=[google_search],
)
