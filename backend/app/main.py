# main.py
from fastapi import FastAPI
from .routes import router as server_router

app = FastAPI(title="Server Management API", version="0.1.0")

app.include_router(server_router)

# Add startup/shutdown events for DB connection if needed
