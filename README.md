# YCombinator_startup
Gather Y Combinator startup data for my research

## Running the Agent

This project requires a few dependencies:

```bash
pip install smolagents openai bs4 requests duckduckgo-search ddgs litellm
```

You can run the agent by executing `agent.py`:

```bash
export OPENAI_API_KEY="your-api-key"
python3 agent.py "Airbnb"
```

## Testing

Tests can be run via:

```bash
python3 -m unittest test_agent.py
```
