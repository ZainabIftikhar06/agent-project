import logging
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, field_validator
from langchain_core.messages import HumanMessage
from app.agents.graph_agent import agent_graph

# Configure Logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Production Multi-Agent REST Engine",
    version="2.1.0",
    description="Enterprise Multi-Agent Orchestration with LangGraph, Safe Tools, SQLite Checkpointing, and Strict Validation"
)

# Input Validation Model
class QueryRequest(BaseModel):
    prompt: str = Field(..., min_length=2, max_length=2000, description="User prompt or query for the multi-agent system")
    thread_id: str = Field(default="default_session", min_length=1, max_length=100, description="Session thread ID for persistence")

    @field_validator("prompt")
    @classmethod
    def validate_prompt_not_empty(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Prompt cannot be empty or contain only whitespace.")
        return value.strip()

class QueryResponse(BaseModel):
    status: str
    thread_id: str
    response: str

@app.get("/")
def health_check():
    return {"status": "online", "engine": "LangGraph Production Engine v2.1 (SQLite Persistence Enabled)"}

@app.post("/api/v1/chat", response_model=QueryResponse, status_code=status.HTTP_200_OK)
def chat_endpoint(request: QueryRequest):
    logger.info(f"Incoming request for thread_id='{request.thread_id}'")
    try:
        config = {"configurable": {"thread_id": request.thread_id}}
        
        initial_state = {
            "messages": [HumanMessage(content=request.prompt)],
            "next_node": "",
            "active_agent": "coder"
        }
        
        final_state = agent_graph.invoke(initial_state, config=config)
        final_message = final_state["messages"][-1].content
        
        logger.info(f"Successfully processed request for thread_id='{request.thread_id}'")
        return QueryResponse(
            status="success",
            thread_id=request.thread_id,
            response=final_message
        )
        
    except ValueError as ve:
        logger.warning(f"Validation error: {str(ve)}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Invalid Request Input: {str(ve)}")
    except TimeoutError as te:
        logger.error(f"Execution Timeout: {str(te)}")
        raise HTTPException(status_code=status.HTTP_504_GATEWAY_TIMEOUT, detail="Agent execution timed out.")
    except Exception as e:
        error_msg = str(e).lower()
        if "rate limit" in error_msg or "429" in error_msg:
            logger.error(f"Rate Limit Exceeded: {str(e)}")
            raise HTTPException(status_code=status.HTTP_429_TOO_MANY_REQUESTS, detail="API Rate limit reached. Please try again later.")
        
        logger.error(f"Graph Execution Exception: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Internal Agent Engine Error: {str(e)}")