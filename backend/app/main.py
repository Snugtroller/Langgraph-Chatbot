import os

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .langgraph_agent import invoke_graph
from .schemas import ChatRequest, ChatResponse

load_dotenv()

app = FastAPI(title="LangGraph Chatbot API", version="0.1.0")

frontend_origin = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")
allowed_origins = [origin.strip() for origin in frontend_origin.split(",") if origin.strip()]
for default_origin in ("http://localhost:5173", "http://localhost:3000"):
    if default_origin not in allowed_origins:
        allowed_origins.append(default_origin)

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest):
    reply = invoke_graph(payload.session_id, payload.message)
    return ChatResponse(session_id=payload.session_id, reply=reply)
