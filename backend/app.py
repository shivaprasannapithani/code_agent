from fastapi import FastAPI
from fastapi.responses import StreamingResponse

from models.schemas import ChatRequest, ChatResponse
from rag.pipeline import RAGPipeline

# Import routers
from routes.upload import router as upload_router
from routes.github import router as github_router

from agent.executor import AgentExecutor

agent = AgentExecutor()

app = FastAPI(title="AI Code Agent")

pipeline = RAGPipeline()

# Register routers
app.include_router(upload_router)
app.include_router(github_router)


@app.get("/")
def home():
    return {
        "message": "AI Code Agent Running 🚀"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    result = agent.run(request.prompt)

    return ChatResponse(
        response=result["response"]
    )


@app.post("/chat/stream")
def stream_chat(request: ChatRequest):

    return StreamingResponse(
        pipeline.stream_ask(request.prompt),
        media_type="text/plain"
    )