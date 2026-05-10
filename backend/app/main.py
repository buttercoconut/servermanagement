from fastapi import FastAPI
from .routes import router

app = FastAPI(title="Server Management API")
app.include_router(router)
