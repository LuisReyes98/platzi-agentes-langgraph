from dotenv import load_dotenv
from langchain.agents import create_agent

load_dotenv()


def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"


agent = create_agent(
    model="openai:gpt-5.4-mini-2026-03-17",
    tools=[get_weather],
    system_prompt="You are a helpful assistant",
)
