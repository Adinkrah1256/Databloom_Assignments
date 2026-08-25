"""Assignment API - Week 2 take-home.
Run with:  fastapi dev main.py
Then open: http://127.0.0.1:8000/docs
"""
from fastapi import FastAPI

from app.routers import assignments

app = FastAPI(
    title="Assignment API",
    description="A small in-memory Assignment API for the Week 2 take-home.",
    version="1.0.0",
)

app.include_router(assignments.router)


@app.get("/", tags=["health"], summary="Health check")
def home():
    return {"status": "ok", "docs": "/docs"}
