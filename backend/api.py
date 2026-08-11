from fastapi import FastAPI

from backend.routes import router

app = FastAPI(
    title="AI Data Analyst Agent",
    description="API for dataset analysis and AI-powered insights",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def root():
    return {
        "message": "AI Data Analyst Agent API",
        "status": "running"
    }