# 🔍 AI Research Agent

An autonomous AI agent built with **LangGraph** and **GPT-4o** that can search the web, read webpages, and execute Python code to answer complex research questions.

## Features

- **ReAct loop** — the agent reasons, acts, observes, and loops until it has a final answer
- **Web search** — powered by Tavily API for real-time results
- **URL reader** — fetches and parses any webpage
- **Python REPL** — executes code for calculations and data analysis
- **Multi-turn memory** — remembers context across the conversation
- **Streamlit UI** — clean chat interface with example prompts

## Architecture

```
User query
    │
    ▼
Agent node (GPT-4o)  ──── use tool ──▶  Tool node
    │                                       │
    │ done                                  │ result
    ▼                                       │
Final answer  ◀────────────────────────────┘
```

## Quick Start

**1. Clone the repo**
```bash
git clone https://github.com/your-username/ai-research-agent
cd ai-research-agent
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Set up API keys**
```bash
cp .env.example .env
# Edit .env and add your keys
```

You'll need:
- [OpenAI API key](https://platform.openai.com/api-keys)
- [Tavily API key](https://tavily.com) (free tier available)

**4. Run the app**
```bash
streamlit run app.py
```

## Example Prompts

- *"What are the latest AI agent frameworks in 2025?"*
- *"Fetch https://example.com and summarise it"*
- *"Calculate compound interest on £5000 at 7% over 10 years"*
- *"Compare Python vs JavaScript for backend development"*

## Running Tests

```bash
pytest tests/ -v
```

## Project Structure

```
ai-research-agent/
├── agent/
│   ├── __init__.py       # Exports the compiled agent
│   ├── graph.py          # LangGraph state machine
│   ├── tools.py          # Tool definitions
│   └── prompts.py        # System prompt
├── tests/
│   └── test_tools.py     # Unit tests
├── app.py                # Streamlit UI
├── requirements.txt
├── .env.example
├── Makefile
└── README.md
```

## Tech Stack

| Component | Library |
|-----------|---------|
| Agent framework | LangGraph |
| LLM | GPT-4o via LangChain |
| Web search | Tavily |
| UI | Streamlit |
| Testing | pytest |

## Extending the Agent

Add a new tool in `agent/tools.py`:

```python
@tool
def my_new_tool(input: str) -> str:
    """Description of what this tool does — the LLM reads this."""
    # your logic here
    return result
```

Then add it to the `tools` list in `agent/graph.py` and you're done.

## License

MIT
