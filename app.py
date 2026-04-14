import os

import streamlit as st
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage

load_dotenv()

from agent.graph import agent

# ── Page config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔍",
    layout="centered",
)

st.title("🔍 AI Research Agent")
st.caption("Powered by LangGraph + GPT-4o · Tools: web search, URL reader, Python REPL")

# ── Check API keys ─────────────────────────────────────────────────────────
missing = [k for k in ["OPENAI_API_KEY", "TAVILY_API_KEY"] if not os.getenv(k)]
if missing:
    st.error(f"Missing environment variables: {', '.join(missing)}. Add them to your `.env` file.")
    st.stop()

# ── Session state ──────────────────────────────────────────────────────────
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []   # list of {"role": ..., "content": ...}

if "langgraph_messages" not in st.session_state:
    st.session_state.langgraph_messages = []  # raw LangChain message objects

# ── Render chat history ────────────────────────────────────────────────────
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ── Example prompts ────────────────────────────────────────────────────────
if not st.session_state.chat_history:
    st.markdown("**Try asking:**")
    examples = [
        "What are the latest developments in AI agents in 2025?",
        "Fetch https://en.wikipedia.org/wiki/Artificial_intelligence and summarise it",
        "Write Python code to calculate the first 10 Fibonacci numbers and run it",
        "Compare LangGraph vs CrewAI for building AI agents",
    ]
    cols = st.columns(2)
    for i, ex in enumerate(examples):
        if cols[i % 2].button(ex, use_container_width=True):
            st.session_state.pending_prompt = ex
            st.rerun()

# ── Handle pending prompt from buttons ────────────────────────────────────
prompt = st.chat_input("Ask me to research anything...")
if "pending_prompt" in st.session_state:
    prompt = st.session_state.pop("pending_prompt")

# ── Process input ──────────────────────────────────────────────────────────
if prompt:
    # Show user message
    st.session_state.chat_history.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Add to LangGraph message history
    st.session_state.langgraph_messages.append(HumanMessage(content=prompt))

    # Run agent
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                result = agent.invoke(
                    {"messages": st.session_state.langgraph_messages}
                )
                response_msg = result["messages"][-1]
                response_text = response_msg.content

                # Update LangGraph history with full result messages
                st.session_state.langgraph_messages = result["messages"]

                st.markdown(response_text)
                st.session_state.chat_history.append(
                    {"role": "assistant", "content": response_text}
                )

            except Exception as e:
                err = f"Something went wrong: {e}"
                st.error(err)
                st.session_state.chat_history.append(
                    {"role": "assistant", "content": err}
                )

# ── Sidebar ────────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("About")
    st.markdown("""
This agent uses a **ReAct loop** (Reason + Act):

1. You ask a question
2. The LLM decides which tool to use
3. The tool result feeds back into the LLM
4. The loop repeats until a final answer is ready

**Tools available:**
- 🔎 `web_search` — Tavily API
- 🌐 `fetch_url` — reads any webpage
- 🐍 `python_repl` — runs Python code
    """)

    st.divider()

    if st.button("🗑️ Clear conversation", use_container_width=True):
        st.session_state.chat_history = []
        st.session_state.langgraph_messages = []
        st.rerun()

    st.divider()
    st.markdown("Built with [LangGraph](https://github.com/langchain-ai/langgraph) · [Source on GitHub](#)")
