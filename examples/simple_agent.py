import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

# 1. Load API key from environment variables
load_dotenv()

# 2. Initialize the Llama model
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.3
)

# 3. Define the Agent's identity (System Prompt) and User Input
system_instruction = SystemMessage(
    content="You are a friendly AI Code Assistant. Explain technical terms in extremely simple language with a 1-line real life example."
)

user_query = HumanMessage(
    content="What is an API?"
)

# 4. Pass messages to the model to get a response
response = llm.invoke([system_instruction, user_query])

# 5. Output the result
print("--- AGENT RESPONSE ---")
print(response.content)