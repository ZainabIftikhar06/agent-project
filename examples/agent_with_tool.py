import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.tools import tool

# 1. Load API key
load_dotenv()

# 2. Define a custom Tool using @tool decorator
@tool
def multiply_numbers(a: float, b: float) -> float:
    """Multiply two numbers together and return the exact result."""
    return a * b

# 3. Initialize Llama model
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

# 4. Bind the tool to the Llama model
tools = [multiply_numbers]
llm_with_tools = llm.bind_tools(tools)

# 5. Test asking a math question that requires the tool
query = "What is 345 multiplied by 892?"
response = llm_with_tools.invoke(query)

# 6. Check what tool Llama wants to call
print("--- AGENT TOOL DECISION ---")
print("Tool Calls Needed:", response.tool_calls)