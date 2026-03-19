from fastapi import FastAPI
from app.agents.starter_agent import app as agent_app
from langchain_core.messages import HumanMessage
api = FastAPI(title="Simple Agent API 🤖")

@api.get("/")
def read_root():
    return {"message": "FastAPI Agent Server Running 🚀"}

@api.post("/chat")
def chat(user_input: str):
    state = {
        "messages":[HumanMessage(content=user_input)]
    }
    result = agent_app.invoke(state)
    return {
        "response": result["messages"][-1].content
    }
@api.get("/health")
def health_check():
    return {"status": "OK", "message": "Server is healthy and running smoothly!"}