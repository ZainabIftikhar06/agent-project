import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage

# 1. Load API key
load_dotenv()

# 2. Define the tool
@tool
def multiply_numbers(a: float, b: float) -> float:
    """Multiply two numbers together and return the exact result."""
    return a * b

# 3. Initialize model and bind tool
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)
tools_map = {"multiply_numbers": multiply_numbers}
llm_with_tools = llm.bind_tools([multiply_numbers])

# 4. User Question
user_question = "What is 345 multiplied by 892?"
messages = [HumanMessage(content=user_question)]

# 5. First AI call (AI decides which tool to use)
ai_response = llm_with_tools.invoke(messages)
messages.append(ai_response)

# 6. Execute the tool if AI requested it
if ai_response.tool_calls:
    tool_call = ai_response.tool_calls[0]
    tool_name = tool_call["name"]
    tool_args = tool_call["args"]
    
    # Run the actual Python function
    tool_result = tools_map[tool_name].invoke(tool_args)
    
    # Send the tool result back to AI as a ToolMessage
    messages.append(ToolMessage(content=str(tool_result), tool_call_id=tool_call["id"]))
    
    # 7. Final AI call to get the formatted answer
    final_response = llm_with_tools.invoke(messages)
    print("--- FINAL ANSWER FROM AGENT ---")
    print(final_response.content)