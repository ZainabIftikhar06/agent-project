import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage

# 1. Load API key
load_dotenv()

# 2. Initialize Llama model
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.7)

# 3. Create an empty list to act as Memory (Conversation History)
chat_history = []

def chat_with_agent(user_input: str):
    # Add user message to history
    chat_history.append(HumanMessage(content=user_input))
    
    # Send full history to AI so it remembers past messages
    response = llm.invoke(chat_history)
    
    # Add AI response to history
    chat_history.append(AIMessage(content=response.content))
    
    return response.content

# --- TEST CONVERSATION ---

# Message 1: Share information
print("User: Hi! My name is Zainab and I am building an AI Agent project.")
reply1 = chat_with_agent("Hi! My name is Zainab and I am building an AI Agent project.")
print("Agent:", reply1)

print("\n-----------------------------------\n")

# Message 2: Ask a question based on memory
print("User: What is my name and what am I building?")
reply2 = chat_with_agent("What is my name and what am I building?")
print("Agent:", reply2)