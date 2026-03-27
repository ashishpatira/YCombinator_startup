import sys
import os
from dotenv import load_dotenv
from smolagents import CodeAgent, DuckDuckGoSearchTool, LiteLLMModel

# Load environment variables from .env file
load_dotenv()

# Initialize the model, assuming the environment has the appropriate API keys set
# E.g. OPENAI_API_KEY for gpt-4o-mini
model = LiteLLMModel("gpt-4o-mini")

# Give the agent access to DuckDuckGo search to look up startups
search_tool = DuckDuckGoSearchTool()

agent = CodeAgent(tools=[search_tool], model=model)

def get_yc_startup_info(startup_name: str) -> str:
    """
    Given a Y Combinator startup name, returns a string containing the URL, description, and business vertical.
    """
    prompt = f"Find information about the Y Combinator startup '{startup_name}'. Specifically, I need its website URL, a short description of its business, and its business vertical/industry. Present the result in a clear format."
    result = agent.run(prompt)
    return result

def main():
    if len(sys.argv) > 1:
        # Process multiple startup names if provided as separate arguments
        for startup in sys.argv[1:]:
            print(f"--- Information for {startup} ---")
            print(get_yc_startup_info(startup))
            print("\n")
    else:
        # Default behavior for demonstration
        startup = "Airbnb"
        print(f"--- Information for {startup} ---")
        print(get_yc_startup_info(startup))

if __name__ == "__main__":
    main()
