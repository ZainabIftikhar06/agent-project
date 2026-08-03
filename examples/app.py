import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

# 1. Load API key
load_dotenv()

# 2. Page Configuration
st.set_page_config(page_title="AI Agent System", page_icon="🤖")
st.title("🤖 Multi-Agent AI System")
st.write("Welcome! Choose an agent and test your system.")

# 3. Sidebar for Options
agent_type = st.sidebar.selectbox(
    "Select Agent Role:",
    ["Python Coder", "Tech Researcher", "Simple Chatbot"]
)

# 4. Initialize Llama Model
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.3)

# 5. User Input Text Box
user_input = st.text_input("Enter your question or prompt here:")

# 6. Submit Button
if st.button("Run Agent"):
    if user_input:
        st.info(f"Running task with **{agent_type}**...")
        
        # Set prompt according to selected agent role
        if agent_type == "Python Coder":
            sys_prompt = "You are an expert Python programmer. Provide clean code."
        elif agent_type == "Tech Researcher":
            sys_prompt = "You are a tech researcher. Explain in 2 easy sentences."
        else:
            sys_prompt = "You are a helpful assistant."
            
        # Get AI Response
        response = llm.invoke([SystemMessage(content=sys_prompt), HumanMessage(content=user_input)])
        
        # Display Result on Screen
        st.success("Response Received:")
        st.write(response.content)
    else:
        st.warning("Please enter a question first!")