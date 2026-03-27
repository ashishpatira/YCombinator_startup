# YCombinator_startup
Gather Y Combinator startup data for my research

## Setup

This project requires a few dependencies:

```bash
pip install smolagents openai bs4 requests duckduckgo-search ddgs litellm python-dotenv
```

Create a `.env` file in the root directory and add your OpenAI API key:

```env
OPENAI_API_KEY=your-api-key
```

## Running the Agent

You can run the agent by executing `agent.py`:

```bash
python3 agent.py "Airbnb"
```

## Testing

Tests can be run via:

```bash
python3 -m unittest test_agent.py
```