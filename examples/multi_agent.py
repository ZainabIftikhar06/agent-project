import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage

# 1. Load API key
load_dotenv()

# 2. Initialize the Llama model
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

# 3. Define Specialist Agents
def coder_agent(user_query: str) -> str:
    system_prompt = SystemMessage(content="You are an expert Python Programmer. Provide short, clean code solutions.")
    response = llm.invoke([system_prompt, HumanMessage(content=user_query)])
    return response.content

def researcher_agent(user_query: str) -> str:
    system_prompt = SystemMessage(content="You are a Tech Researcher. Summarize concepts in 2 simple sentences.")
    response = llm.invoke([system_prompt, HumanMessage(content=user_query)])
    return response.content

# 4. Define Supervisor Agent (Routes the query to the correct worker)
def supervisor_agent(user_query: str) -> str:
    routing_prompt = SystemMessage(
        content="You are a Supervisor. Decide if the user request needs a 'Coder' or 'Researcher'. Reply with ONLY the word 'Coder' or 'Researcher'."
    )
    decision = llm.invoke([routing_prompt, HumanMessage(content=user_query)]).content.strip()
    
    print(f"--- SUPERVISOR DECISION: Route to [{decision}] ---")
    
    # Direct task to the appropriate agent
    if "Coder" in decision:
        return coder_agent(user_query)
    else:
        return researcher_agent(user_query)

# 5. Test with a Coding Question
query = "Write a Python function to check if a string is a palindrome."
result = supervisor_agent(query)

print("\n--- FINAL WORKER RESPONSE ---")
print(result)