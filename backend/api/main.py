

from fastapi import FastAPI
from datetime import datetime, timezone
from backend.api.github_routes import router as github_router

app = FastAPI(
    title="CogniStream API",
    description="Developer Flow-State and Cognitive Load Analytics",
    version="1.0.0"
)

# Register GitHub Analytics routes
app.include_router(github_router)


@app.get("/")
def home():
    return {
        "project": "CogniStream",
        "message": "Developer Analytics API is running",
        "status": "active"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "CogniStream Backend",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
