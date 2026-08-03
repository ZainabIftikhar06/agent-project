import time
import queue
import threading
from langchain_groq import ChatGroq
from dotenv import load_dotenv

# 1. Load API key
load_dotenv()

# 2. Initialize LLM
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

# 3. Create a Task Queue (Wait List)
task_queue = queue.Queue()

# 4. Background Worker Function (Simulating Celery Worker)
def background_worker():
    while True:
        # Get task from queue
        task = task_queue.get()
        if task is None:
            break # Stop worker
            
        print(f"\n[Background Worker] ⚙️ Processing Task: '{task}'...")
        
        # Call Llama Model in background
        response = llm.invoke(f"Provide a 1-sentence summary of: {task}")
        
        print(f"\n[Background Worker] ✅ Task Done!\nResult: {response.content}")
        task_queue.task_done()

# 5. Start Background Thread
worker_thread = threading.Thread(target=background_worker, daemon=True)
worker_thread.start()

# --- MAIN APP LOGIC ---
print("--- User sends 2 heavy tasks ---")

# Add tasks to queue without freezing the main program
task_queue.put("Quantum Computing")
task_queue.put("Artificial General Intelligence")

print("👉 Tasks added to queue! Main program continues working instantly...")

# Wait for queue to finish processing background tasks
task_queue.join()
print("\n--- All background tasks finished! ---")