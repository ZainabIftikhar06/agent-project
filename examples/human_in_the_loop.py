import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

# 1. Load API key
load_dotenv()

# 2. Initialize Llama model
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

def execute_action(action_type: str, details: str):
    # Check if the action is critical or risky
    if "delete" in action_type.lower() or "payment" in action_type.lower():
        print(f"\n⚠️ CRITICAL ACTION DETECTED: [{action_type.upper()}]")
        print(f"Details: {details}")
        
        # ASK FOR HUMAN APPROVAL (Human-in-the-Loop)
        user_approval = input("👉 Human-in-the-loop: Do you approve this action? (yes/no): ")
        
        if user_approval.lower() != "yes":
            return "❌ Action cancelled by Human Supervisor."
            
    return f"✅ Action [{action_type}] executed successfully!"

# --- TEST SCENARIOS ---

# Scenario 1: Low risk task (No human intervention needed)
print("--- SCENARIO 1: Safe Task ---")
print(execute_action("read_file", "Reading user log data"))

print("\n-----------------------------------\n")

# Scenario 2: High risk task (Human intervention triggered)
print("--- SCENARIO 2: Risky Task ---")
print(execute_action("delete_database", "Deleting all temporary table records"))