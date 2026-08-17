from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

from database.database import Base, engine

from models.schemas import (
    ChatRequest,
    ChatResponse,
)

from agent.graph import AICodeAgent

from routes.auth import router as auth_router
from routes.upload import router as upload_router
from routes.github import router as github_router


# --------------------------------
# Create database tables
# --------------------------------

Base.metadata.create_all(
    bind=engine
)


# --------------------------------
# FastAPI
# --------------------------------

app = FastAPI(
    title="AI Code Agent"
)


# --------------------------------
# CORS
# --------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------
# LangGraph Agent
# --------------------------------

agent = AICodeAgent()


# --------------------------------
# Routers
# --------------------------------

app.include_router(
    auth_router
)

app.include_router(
    upload_router
)

app.include_router(
    github_router
)


# --------------------------------
# Home
# --------------------------------

@app.get("/")
def home():

    return {
        "message": "AI Code Agent Running 🚀"
    }


# --------------------------------
# Normal Chat
# --------------------------------

@app.post(
    "/chat",
    response_model=ChatResponse,
)
def chat(
    request: ChatRequest,
):

    result = agent.run(
        request.prompt
    )

    return ChatResponse(
        response=result["response"]
    )


# --------------------------------
# Streaming Chat
# --------------------------------

@app.post("/chat/stream")
def stream_chat(
    request: ChatRequest,
):

    return StreamingResponse(
        agent.stream(
            request.prompt
        ),
        media_type="text/plain",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
        },
    )