from fastapi import FastAPI, HTTPException, Depends, Request
from dotenv import load_dotenv
from .api.search import router as search_router
from .services.auth_service import auth_service

# Load environment variables
load_dotenv()

app = FastAPI(
    title="Physical AI & Humanoid Robotics RAG API",
    description="API for the Physical AI & Humanoid Robotics book RAG chatbot",
    version="1.0.0"
)

# Include the search API routes
app.include_router(search_router, prefix="/api/v1")

def verify_api_key(request: Request):
    """Dependency to verify API key"""
    api_key = request.headers.get("X-API-Key")
    if not api_key or not auth_service.validate_api_key(api_key):
        raise HTTPException(status_code=401, detail="Invalid or missing API key")
    return api_key

@app.get("/")
def read_root():
    return {"message": "Physical AI & Humanoid Robotics RAG API"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "version": "1.0.0"}

@app.get("/api/v1/docs")
def api_docs():
    return {"message": "API documentation available at /docs when running in development"}