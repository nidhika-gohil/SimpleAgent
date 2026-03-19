import os
from typing import Annotated, TypedDict, Sequence

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage
from langchain_core.tools import tool
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode

load_dotenv()

# ─────────────────────────────────────────
# STATE
# Holds the conversation history.
# add_messages automatically appends new messages instead of overwriting.
# ─────────────────────────────────────────

class AgentState(TypedDict):
  messages: Annotated[Sequence[BaseMessage], add_messages]


# ─────────────────────────────────────────
# TOOLS
# Functions the LLM can call when needed.
# ─────────────────────────────────────────

@tool
def calculator(expression: str) -> str:
  """Evaluate a mathematical expression. Example: '2 + 2 * 5'"""
  try:
    return f"Result: {eval(expression)}"
  except Exception:
    return "Invalid expression"

tools = [calculator]


# ─────────────────────────────────────────
# LLM
# Bind tools so the model knows it can call them.
# ─────────────────────────────────────────

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0).bind_tools(tools)


# ─────────────────────────────────────────
# NODES
# Each node is a step in the agent's reasoning loop.
#
#   agent_node  → asks the LLM what to do next
#   tool_node   → executes any tool the LLM requested
# ─────────────────────────────────────────

def agent_node(state: AgentState):
  response = llm.invoke(state["messages"])
  return {"messages": [response]}

tool_node = ToolNode(tools)


# ─────────────────────────────────────────
# ROUTING
# After the agent responds, decide what happens next:
#   • LLM wants to call a tool → go to "tools" node
#   • LLM has a final answer   → end the loop
# ─────────────────────────────────────────

def should_continue(state: AgentState):
  last_message = state["messages"][-1]
  return "tools" if last_message.tool_calls else END


# ─────────────────────────────────────────
# GRAPH
# Wires everything together into a loop:
#
#   [agent] → (has tool calls?) → [tools] → [agent] → ...
#                ↓ no
#              [END]
# ─────────────────────────────────────────

workflow = StateGraph(AgentState)

workflow.add_node("agent", agent_node)
workflow.add_node("tools", tool_node)

workflow.set_entry_point("agent")

workflow.add_conditional_edges("agent", should_continue)  # langgraph infers the map automatically
workflow.add_edge("tools", "agent")

app = workflow.compile()