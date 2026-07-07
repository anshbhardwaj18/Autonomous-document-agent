from fastapi import FastAPI
from app.api.agent import router

app = FastAPI(
    title="Autonomous Document Agent",
    version="1.0.0"
)

app.include_router(router)