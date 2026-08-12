"""
INVESTCOPS AI - FastAPI Backend
Main application entry point
"""

from fastapi import FastAPI

app = FastAPI(
    title="INVESTCOPS AI Backend",
    description="Agentic Digital Investigation Platform",
    version="0.1.0",
)


@app.get("/")
async def root():
    return {"message": "INVESTCOPS AI Backend"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
