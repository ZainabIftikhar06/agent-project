import sqlite3
from typing import Annotated, TypedDict
from typing_extensions import Literal
from langchain_core.messages import BaseMessage, SystemMessage
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.sqlite import SqliteSaver
import re

from app.core.config import get_llm
from app.tools.custom_tools import tools_list

# Helper function to remove leaked tool tags from output text
def clean_tool_leaks(message: BaseMessage) -> BaseMessage:
    if hasattr(message, "content") and isinstance(message.content, str):
        # Strip raw <function=...>...</function> tags leaked in string output
        cleaned_text = re.sub(r'<function=.*?</function>', '', message.content)
        message.content = cleaned_text.strip()
    return message

# 1. Define Production Agent State
class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    next_node: str
    active_agent: str

llm = get_llm(temperature=0.2)
llm_with_tools = llm.bind_tools(tools_list)

# 2. Define Stateful Nodes
def supervisor_node(state: AgentState) -> dict:
    routing_prompt = SystemMessage(
        content="You are a Supervisor. Analyze the user prompt. Decide if it requires 'coder' or 'researcher'. Reply with ONLY 'coder' or 'researcher'."
    )
    user_msgs = [m for m in state["messages"] if m.type == "human"]
    target_msg = user_msgs[-1] if user_msgs else state["messages"][-1]
    
    response = llm.invoke([routing_prompt, target_msg])
    decision = response.content.strip().lower()
    
    target = "coder" if "coder" in decision else "researcher"
    return {"next_node": target}

def coder_node(state: AgentState) -> dict:
    # Strict prompt added to prevent raw function leaks
    system_prompt = SystemMessage(
        content=(
            "You are a Senior Python Developer. Provide clean, well-commented code solutions. "
            "STRICT RULE: Only use tools when a calculation or function call is explicitly requested. "
            "Do NOT output raw function tags like <function=...> in normal text responses."
        )
    )
    response = llm_with_tools.invoke([system_prompt] + state["messages"])
    cleaned_response = clean_tool_leaks(response)
    return {"messages": [cleaned_response], "active_agent": "coder"}

def researcher_node(state: AgentState) -> dict:
    # Strict prompt added to prevent raw function leaks
    system_prompt = SystemMessage(
        content=(
            "You are a Tech Researcher. Provide a concise, clear technical response. "
            "STRICT RULE: Only use tools when a calculation or function call is explicitly requested. "
            "Do NOT output raw function tags like <function=...> in normal text responses."
        )
    )
    response = llm_with_tools.invoke([system_prompt] + state["messages"])
    cleaned_response = clean_tool_leaks(response)
    return {"messages": [cleaned_response], "active_agent": "researcher"}

# 3. Dynamic Router Functions
def route_decision(state: AgentState) -> Literal["coder", "researcher"]:
    return state["next_node"]

def should_continue(state: AgentState) -> Literal["tools", END]:
    last_message = state["messages"][-1]
    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"
    return END

def route_after_tools(state: AgentState) -> Literal["coder", "researcher"]:
    return state.get("active_agent", "coder")

# 4. Construct Graph
workflow = StateGraph(AgentState)

workflow.add_node("supervisor", supervisor_node)
workflow.add_node("coder", coder_node)
workflow.add_node("researcher", researcher_node)
workflow.add_node("tools", ToolNode(tools_list))

# Edges
workflow.add_edge(START, "supervisor")

workflow.add_conditional_edges(
    "supervisor",
    route_decision,
    {
        "coder": "coder",
        "researcher": "researcher"
    }
)

workflow.add_conditional_edges("coder", should_continue, ["tools", END])
workflow.add_conditional_edges("researcher", should_continue, ["tools", END])
workflow.add_conditional_edges("tools", route_after_tools, ["coder", "researcher"])

# 5. SQLite Checkpointer
conn = sqlite3.connect("checkpoints.sqlite", check_same_thread=False)
memory_checkpointer = SqliteSaver(conn)
agent_graph = workflow.compile(checkpointer=memory_checkpointer)