import operator
from typing import Annotated, TypedDict

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import END, StateGraph
from langgraph.prebuilt import ToolNode

from agent.prompts import SYSTEM_PROMPT
from agent.tools import fetch_url, python_repl, web_search

# ── Tools ──────────────────────────────────────────────────────────────────
tools = [web_search, fetch_url, python_repl]

# ── LLM ───────────────────────────────────────────────────────────────────
llm = ChatOpenAI(model="gpt-4o", temperature=0, streaming=True)
llm_with_tools = llm.bind_tools(tools)


# ── State ──────────────────────────────────────────────────────────────────
class AgentState(TypedDict):
    messages: Annotated[list, operator.add]


# ── Nodes ──────────────────────────────────────────────────────────────────
def agent_node(state: AgentState):
    """The main reasoning node. Calls the LLM and decides what to do next."""
    messages = [SystemMessage(content=SYSTEM_PROMPT)] + state["messages"]
    response = llm_with_tools.invoke(messages)
    return {"messages": [response]}


def should_continue(state: AgentState) -> str:
    """Routing function: go to tools or end?"""
    last_message = state["messages"][-1]
    if last_message.tool_calls:
        return "tools"
    return END


# ── Graph ──────────────────────────────────────────────────────────────────
tool_node = ToolNode(tools)

graph_builder = StateGraph(AgentState)
graph_builder.add_node("agent", agent_node)
graph_builder.add_node("tools", tool_node)

graph_builder.set_entry_point("agent")
graph_builder.add_conditional_edges("agent", should_continue)
graph_builder.add_edge("tools", "agent")  # loop back after tool use

agent = graph_builder.compile()
