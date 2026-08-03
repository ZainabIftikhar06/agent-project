import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# 1. Load API key from the .env file
load_dotenv()

# 2. Initialize the Llama 3 model
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

# 3. Send a test question to the model
response = llm.invoke("Hello! Say 'Setup successful' in English.")

# 4. Print the output from Llama
print("Llama Response:\n", response.content)